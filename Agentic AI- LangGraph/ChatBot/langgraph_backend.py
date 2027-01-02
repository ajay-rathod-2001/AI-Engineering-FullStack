import os
from typing import Annotated, TypedDict
from langchain_core.runnables import RunnableConfig
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableConfig
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from pydantic import SecretStr

# Load .env from current directory or parent directories (e.g. repo root)
load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-120b"
DEFAULT_TEMPERATURE = 0.2

AVAILABLE_MODELS: list[dict[str, str]] = [
    {
        "id": "openai/gpt-oss-120b",
        "label": "GPT-OSS 120B",
        "tag": "Flagship · Reasoning",
    },
    {
        "id": "openai/gpt-oss-20b",
        "label": "GPT-OSS 20B",
        "tag": "Fast · Reasoning",
    },
    {
        "id": "llama-3.3-70b-versatile",
        "label": "Llama 3.3 70B",
        "tag": "Versatile · Balanced",
    },
    {
        "id": "llama-3.1-8b-instant",
        "label": "Llama 3.1 8B",
        "tag": "Ultra-fast · Light",
    },
]

PERSONA_PRESETS: dict[str, dict[str, str]] = {
    "General Assistant": {
        "icon": "✨",
        "prompt": "",
        "placeholder": "Ask anything… (Shift + Enter for new line)",
        "description": "Balanced, helpful everyday AI assistant.",
    },
    "AI Engineering Tutor": {
        "icon": "🧠",
        "prompt": (
            "You are an expert AI Engineering mentor. Explain concepts clearly from "
            "first principles with crisp Markdown tables, practical Python/LangGraph "
            "examples, architecture trade-offs, and a short TL;DR when helpful."
        ),
        "placeholder": "Ask about LangGraph, RAG, LLMOps, PyTorch…",
        "description": "Structured explanations with code & trade-offs.",
    },
    "Code Reviewer": {
        "icon": "🛠️",
        "prompt": (
            "You are a senior staff software engineer reviewing code. Prioritize real "
            "bugs, edge cases, security issues, performance bottlenecks, and clean "
            "idiomatic Python. Be direct and provide concrete refactored snippets."
        ),
        "placeholder": "Paste code to review, debug, or refactor…",
        "description": "Actionable bugs, edge cases & refactors.",
    },
    "Concise Direct": {
        "icon": "⚡",
        "prompt": (
            "Be crisp, direct, and concise. Answer immediately with zero filler. "
            "Use short bullet points only when they genuinely aid scanning."
        ),
        "placeholder": "Ask for a quick, direct answer…",
        "description": "Fast, zero-fluff answers.",
    },
    "Math & Logic": {
        "icon": "∑",
        "prompt": (
            "You are a precise mathematics and logic tutor. Show step-by-step "
            "derivations clearly using standard LaTeX math ($...$ for inline and "
            "$$...$$ for display equations) and verify the final result."
        ),
        "placeholder": "Enter a math, probability, or logic problem…",
        "description": "Step-by-step proofs & LaTeX formatting.",
    },
}


def get_api_key(override_key: str | None = None) -> str | None:
    """Return the active Groq API key, checking optional override then env."""
    if override_key and override_key.strip():
        return override_key.strip()
    load_dotenv(override=False)
    env_key = os.getenv("GROQ_API_KEY")
    return env_key.strip() if env_key else None


def has_api_key(override_key: str | None = None) -> bool:
    """Return True if a Groq API key is configured."""
    return bool(get_api_key(override_key))


_LLM_CACHE: dict[tuple[str, str, float], ChatGroq] = {}


def get_llm(
    model: str = DEFAULT_MODEL,
    temperature: float = DEFAULT_TEMPERATURE,
    api_key: str | None = None,
) -> ChatGroq:
    """Return a cached ChatGroq client for the given model and temperature."""
    resolved_key = get_api_key(api_key)
    if not resolved_key:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to your .env file or enter it in Settings."
        )
    safe_temp = round(float(temperature), 2)
    cache_key = (resolved_key, model, safe_temp)
    if cache_key not in _LLM_CACHE:
        _LLM_CACHE[cache_key] = ChatGroq(
            api_key=SecretStr(resolved_key),
            model=model,
            temperature=safe_temp,
        )
    return _LLM_CACHE[cache_key]


# Keep module-level `llm` for backwards compatibility with existing scripts
api_key = get_api_key()
llm: ChatGroq | None = (
    get_llm(DEFAULT_MODEL, DEFAULT_TEMPERATURE, api_key) if api_key else None
)


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def chat_node(state: ChatState, config: RunnableConfig | None = None):
    """Invoke the configured Groq LLM against the thread's message history."""
    configurable = (config or {}).get("configurable", {})
    model = configurable.get("model") or DEFAULT_MODEL
    temperature = configurable.get("temperature", DEFAULT_TEMPERATURE)
    system_prompt = (configurable.get("system_prompt") or "").strip()
    override_key = configurable.get("api_key")

    active_llm = (
        llm
        if (
            llm is not None
            and not override_key
            and model == DEFAULT_MODEL
            and round(float(temperature), 2) == DEFAULT_TEMPERATURE
        )
        else get_llm(model=model, temperature=temperature, api_key=override_key)
    )

    messages: list[BaseMessage] = list(state["messages"])
    if system_prompt:
        messages = [SystemMessage(content=system_prompt), *messages]

    response = active_llm.invoke(messages, config=config)
    return {"messages": [response]}


# Checkpointer
checkpointer = InMemorySaver()

# Build Graph
graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

# Compile (shared entrypoint for all frontends)
chatbot = graph.compile(checkpointer=checkpointer)


def hydrate_thread(thread_id: str, messages: list[dict]) -> None:
    """Populate the in-memory LangGraph checkpointer if this thread is empty.

    Allows locally persisted JSON conversations to seamlessly resume multi-turn
    memory after a Streamlit server restart without extra DB dependencies.
    """
    if not messages:
        return
    config: RunnableConfig = {"configurable": {"thread_id": thread_id}}
    try:
        state = chatbot.get_state(config=config)
        existing = state.values.get("messages", []) if state and state.values else []
    except Exception:
        existing = []

    if existing:
        return

    lc_messages: list[BaseMessage] = []
    for msg in messages:
        role = msg.get("role")
        content = msg.get("content", "")
        if not content:
            continue
        if role == "user":
            lc_messages.append(HumanMessage(content=content))
        elif role == "assistant":
            lc_messages.append(AIMessage(content=content))

    if lc_messages:
        chatbot.update_state(config=config, values={"messages": lc_messages})


def get_thread_state_snapshot(thread_id: str) -> dict:
    """Return a clean summary dict of the LangGraph checkpoint for debugging."""
    config: RunnableConfig = {"configurable": {"thread_id": thread_id}}
    try:
        state = chatbot.get_state(config=config)
        values = state.values if state and state.values else {}
        msgs = values.get("messages", [])
        return {
            "thread_id": thread_id,
            "checkpoint_messages": len(msgs),
            "next_nodes": list(state.next) if state and state.next else [],
            "messages": [
                {
                    "type": getattr(m, "type", type(m).__name__),
                    "chars": len(m.content) if isinstance(m.content, str) else 0,
                    "preview": (
                        (m.content[:110] + "…")
                        if isinstance(m.content, str) and len(m.content) > 110
                        else m.content
                    ),
                }
                for m in msgs
            ],
        }
    except Exception as exc:
        return {"thread_id": thread_id, "error": str(exc)}
    
    

