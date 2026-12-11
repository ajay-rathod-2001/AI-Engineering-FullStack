# 🤖 AGENTIC AI: LangGraph

## 📊 Curriculum:

1. Foundations of Agentic AI
2. LangGraph Fundamentals
3. Advanced LangGraph
4. AI Agents
5. Agentic RAG Application
6. Productanization

## ⚠️ Generative AI:

- Definition: Generative AI refers to a class of artificial intelligence models that can create new content -- such as text, images, audio, code, or video --that resembles human-created data.

* LLms based apps like Chat GPT
* Diffusion models for images
* Code generating LLMs like codeLlama
* TTS models like ElevenLabs
* Video gen models like Sora

## 🔀 Generative AI Vs Traditional AI :

- Traditional AI About finding pattern in data and giving predictions.
- Generative AI is about learning the distribution of data so that it can generate a new sample from it.
- The best part of Generative Ai is that it can mimic humans.

### 👨‍🏫 Application Areas :

- Creative and Business Writting.
- Software Development.
- Customer Support.
- Education
- Designing...etc.

- Generative AI is constantly evolving and improving.

##### ⚠️ Problem [Goal- To hire a backend Enginner!]:

        i]. Creating a JD.
        ii]. Posting the JD to a job platform
        iii]. Shortlisting
        iv]. Interviewing
        v]. Rolling an offer letter

##### ❌ Problems:

     - Reactive
     - No Memory
     - Generic Adice
     - Cant's take actions

### 💥 Conclusion:

- Generative AI about creating content, Agentic AI about solving a goal.
- Generative Ai is reactive, Agentic AI proactive(Autonomous).
- Generative AI is a building block of Agentic AI.

# 🤖⚠️ Agentic AI:

Q) What is Agentic AI?

- Definition: Agentic AI is a type of AI can up a task or goal from a user and then work toward completing it on it's own, with minimal human guidance.
- It plans, takes action, adapts to changes, and seeks help only when necessary

## 🔰♻️ Key Characteristics :

    🔰 Agentic AI :
    |→ Autonomous
    |→ Goal Oriented
    |→ Planning
    |→ Reasoning
    |→ Adaptability
    |→ Context Awareness

### 1. 👨‍🏫 Autonomy:

Autonomy refers to the AI system's ability to make decision and take on its own to achieve a given goal, without needing step-by-step human instructions.

- Our AI recuiter is autonomous
- It's proactive

##### \* Autonomy in multiple factes:

        a. Execution
        b. Decision Making.
        c. Tool usage.

##### \* Autonomy can be controlled:

    a. Permission :- Limit what tools or actions the can perform independently. (Can screen candidates, but needs approval before rejecting anyone.)

    b. Human-in-the-loop(HITL) :- Insert checkpoints where human approval is required before continuing. ( Can I post this JD)

    c. Override Controls :- Allow users  to stop, pause, or change the agent's behaviour at any time. (pause screening command to halt resume processing)

    d. Guardrails / Policies :- Define hard rules or ethical boundaries the agent must follow. (Never schedule interviews on weekends.)

##### \* Autonomy Can be Dangerous :

        a. The application autonomously sends out job offers with incoorect salaries or terms.
        b. The application shortlists candidates by age or nationality, violating anti-discrimination laws.
        c. The applications spending extra on LikenDin ads.

### 2. 🎯 Goal-Oriented Operation:

Being goal-oriented means that the AI system operates with a persistent objective in mind and continuously directs its actions to achieve that objective rather than just responding to isolated prompts.
Key Points:

- Goals act as a compass for autonomy.
- Goals can come with constraints.
- Goals are stored in core memory.
- Goals can be altered.

### 3. 📋 Planning :

                Planning is the agent's ability to break down a high-level goal into a structured sequence of actions or subgoals and decide the best path to achieve the desired outcome.

                Step 1: Generating Multiple Candidate Plans

                - Plan A: Post jobs on LinkedIn, GitHub, AngelList.
                - Plan B: Use internal referrals and hiring agencies.

                Step 2: Evaluate Each Plan

                - Efficiency: Which is faster?
                - Tool Availability: Are the required tools available?
                - Cost: Does it require a premium tool?
                - Risk: Will it fail or result in no applications?
                - Alignment: Does it follow the constraints?

                Step 3: Select the Best Plan

                1. Human-in-the-Loop (HITL) Input

                - Example: Which of these options do you prefer?

                2. Pre-programmed Policy

                - Example: Favor low-cost channels first.

### 4. 💡 Reasoning :

Reasoning is the cognitive process through which an agentic AI system interprets information, draws conclusions, and makes decisions, both while planning and while executing actions in real time.

                A) Reasoning During Planning :

                - Goal Decomposition: Break down abstract goals into concrete steps.
                - Tool Selection: Decide which tools will be needed for which steps.
                - Resource Estimation: Estimate time, dependencies, and risks.

                B) Reasoning During Execution :

                - Decision Making: Choosing between options.
                - HITL Handling: Knowing when to pause and ask for help.
                - Error Handling: Interpreting tool/API failures and recovering.

### 5. 🔄 Adaptability:

It is the agent's ability to modify its plans, strategies, or actions in response to unexpected conditions while staying aligned with the goal.

                Examples:
                - Failures: Calendar API failure.
                - External Feedback: Less number of applications.
                - Changing Goals: Hiring a freelancer.

### 6. 🌐 Context Awareness :

It is the agent's ability to understand, retain, and utilize relevant information from the ongoing task, past interactions, user preferences, and environmental cues to make better decisions throughout a multi-step process.

                A) Types of Context :

                i. The original goal.
                ii. Progress till now and interaction history.
                iii. Environment state.
                iv. Tool responses.
                v. User-specific preferences.
                vi. Policy or Guardrails.

                B) Implementation of Context Awareness :- Context awareness is implemented through memory.

                C) Short-Term Memory: Current session.

                D) Long-Term Memory: Information retained across sessions.

## 🧩 Components of Agentic AI:

The main components are:

- 🧠 Brain
- ⚙️ Orchestrator
- 🛠️ Tools
- 💾 Memory
- 👨‍💼 Supervisor

### 1. 🧠 Brain :

The Brain is responsible for thinking, planning, reasoning, and decision-making.

                A) Goal Interpretation :-  Understands user instructions and translates them into objectives.

                B) Planning :- Breaks high-level goals into subgoals and ordered steps.

                C) Reasoning :- Makes decisions, resolves ambiguity, and evaluates trade-offs.

                D) Tool Selection :- Chooses which tools to use at a given step.

                E) Communication :- Generates natural language outputs for humans or other agents.

### 2. ⚙️ Orchestrator :

It is the manager (Nervous System).

                A) Task Sequencing - Determines the order of actions (Step 1, Step 2...).
                B) Conditional Routing - Directs workflow based on context. - Example: If failure occurs, retry or escalate.
                C) Retry Logic - Handles failed tool calls or reasoning attempts with backoff.
                D) Looping & Iteration - Repeats steps when necessary.
                E) Delegation - Decides whether to hand off work to tools, LLM, or humans.

### 3. 🛠️ Tools :

Tools allow the agent to interact with external systems and retrieve information.

                A) External Actions :- Perform API calls

                B) Knowledge Base Access :- Retrieve factual or domain-specific information to ground responses.

### 4. 💾 Memory :

Memory stores and tracks information required by the agent.

                A) Short-Term Memory :- Maintains the active session context:
                                - Recent user messages.
                                - Tool calls.
                                - Immediate decisions.

                B) Long-Term Memory :-
                                - Persists high-level goals.
                                - Stores past interactions.
                                - Stores user preferences and decisions across sessions.

                C) State Tracking :-
                                - Monitors what's completed.
                                - Monitors what's pending.
                                Example: JD posted or offer sent.

### 5. 👨‍💼 Supervisor :

The Supervisor provides oversight and ensures that the agent follows the required policies.

                A) Approval Request (HITL) :-

                - Agent checks with a human before high-risk actions.
                - Example: Sending offers.

                B) Guardrails Enforcement :-
                - Blocks unsafe or non-compliant behavior.

                C) Edge Case Escalation :-
                - Alerts humans when uncertainty or conflict arises.
