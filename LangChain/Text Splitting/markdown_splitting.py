from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
## AI-Driven Web Search & Discovery
Modern search platforms combine traditional web indexing with AI capabilities to help users find information, explore topics, generate content, and stay updated with real-time news and market snapshots.

## Overview
Aspect	Details
Purpose	Help users discover answers, visual media, news, and tools from a single starting point with AI assistance
Core Concept	Traditional search and discovery paired with conversational and visual AI tools
Typical Use Cases	Quick fact lookups, current headlines, weather and market checks, image/text creation, and visual or voice search

## Key Features
AI text and image creation: Offers built-in AI tools for generating text and visuals alongside standard web search.

Multimodal search: Supports typing queries, using voice input, and searching with images.

Real-time updates: Surfaces current news headlines, local weather conditions, and live market or commodity figures.

Quick discovery modules: Brings together trending stories, interactive quizzes, games, and category shortcuts in one feed.

Personalisation and rewards: Provides account preferences, quick links, and loyalty or rewards programmes.

How It Fits Together
Enter a query: Start with a keyword, question, voice prompt, image, or AI creation prompt.

Explore results and feeds: Browse matching web results, visual cards, news stories, or interactive modules.

Refine or act: Narrow down the topic, switch categories or languages, or open relevant sources to dig deeper.

not table formated
AI-Driven Web Search & Discovery
Modern search platforms combine traditional web indexing with AI capabilities to help users find information, explore topics, generate content, and stay updated with real-time news and market snapshots.

## Overview
Purpose: Help users discover answers, visual media, news, and tools from a single starting point with AI assistance.

Core Concept: Traditional search and discovery paired with conversational and visual AI tools.

Typical Use Cases: Quick fact lookups, current headlines, weather and market checks, image or text creation, and visual or voice search.

## Key Features
AI text and image creation: Offers built-in AI tools for generating text and visuals alongside standard web search.

Multimodal search: Supports typing queries, using voice input, and searching with images.

Real-time updates: Surfaces current news headlines, local weather conditions, and live market or commodity figures.

Quick discovery modules: Brings together trending stories, interactive quizzes, games, and category shortcuts in one feed.

Personalisation and rewards: Provides account preferences, quick links, and loyalty or rewards programmes.

How It Fits Together
Enter a query: Start with a keyword, question, voice prompt, image, or AI creation prompt.

Explore results and feeds: Browse matching web results, visual cards, news stories, or interactive modules.

Refine or act: Narrow down the topic, switch categories or languages, or open relevant sources to dig deeper."""

splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.MARKDOWN,
    chunk_size = 300,
    chunk_overlap = 0,
)

# Perform the split
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks[0])