import os
import re
import json
from typing import TypedDict
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.graph import StateGraph, START, END

# -------------------------------------------------
# CONFIG
# -------------------------------------------------

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

llm = ChatGroq(
    model="qwen/qwen3-32b",
    temperature=0.3,
    api_key=groq_api_key,
)

search_tool = TavilySearch(
    max_results=5,
    api_key=tavily_api_key,
)

# -------------------------------------------------
# STATE
# -------------------------------------------------

class YoutubeState(TypedDict, total=False):
    topic: str
    research_plan: str
    research: str
    script: str
    seo: str
    thumbnail: str
    scene_prompts: str
    storyboard: str
    ltx_prompts: str  # FIX: added separate field for ltx_prompts


# -------------------------------------------------
# PLANNER AGENT
# -------------------------------------------------

def planner_node(state: YoutubeState):

    prompt = f"""
You are a YouTube content strategist.

Topic:
{state["topic"]}

Create 5 important research questions
that should be investigated before creating
a YouTube video.

Return as a numbered list.
"""

    response = llm.invoke(prompt)

    return {
        "research_plan": response.content
    }


# -------------------------------------------------
# RESEARCH AGENT
# -------------------------------------------------

def research_node(state: YoutubeState):

    topic = state["topic"]

    queries = [
        topic,
        f"{topic} statistics",
        f"{topic} trends",
        f"{topic} examples",
        f"{topic} future outlook"
    ]

    content = []

    for query in queries:

        try:
            results = search_tool.invoke({"query": query})

            if isinstance(results, dict) and "results" in results:

                for r in results["results"]:

                    content.append(
                        f"""
QUERY: {query}

TITLE: {r.get("title")}

URL: {r.get("url")}

CONTENT:
{r.get("content")}
"""
                    )

        except Exception as e:
            content.append(f"Search failed for {query}: {e}")

    return {
        "research": "\n\n".join(content)
    }


# -------------------------------------------------
# SCRIPT WRITER
# -------------------------------------------------

def script_node(state: YoutubeState):

    prompt = f"""
You are an expert YouTube script writer.

Topic:
{state["topic"]}

Research Plan:
{state["research_plan"]}

Research:
{state["research"]}

Generate:

1. Hook
2. Intro
3. Main Content
4. Conclusion
5. Call To Action

Length:
1000-1500 words.

Write naturally and engagingly.
"""

    response = llm.invoke(prompt)

    return {
        "script": response.content
    }


# -------------------------------------------------
# SEO AGENT
# -------------------------------------------------

def seo_node(state: YoutubeState):

    prompt = f"""
You are a YouTube SEO expert.

Topic:
{state["topic"]}

Video Script:
{state["script"]}

Generate:

1. 5 SEO Optimized Titles
2. SEO Description
3. 20 Tags
4. Video Chapters
"""

    response = llm.invoke(prompt)

    return {
        "seo": response.content
    }


# -------------------------------------------------
# THUMBNAIL AGENT
# -------------------------------------------------

def thumbnail_node(state: YoutubeState):

    prompt = f"""
Topic:
{state["topic"]}

Video Script:
{state["script"]}

Generate 10 thumbnail text ideas.

Rules:
- 2 to 5 words
- High CTR
- Curiosity driven
- Emotional if possible
"""

    response = llm.invoke(prompt)

    return {
        "thumbnail": response.content
    }


# -------------------------------------------------
# SCENE AGENT
# -------------------------------------------------

def scene_node(state: YoutubeState):  # FIX: now included in graph

    prompt = f"""
Topic:
{state["topic"]}

Video Script:
{state["script"]}

Create 10 cinematic scene prompts.

For each scene provide:

- Scene Title
- Visual Description
- AI Image Prompt

Compatible with:
Midjourney
Flux
Stable Diffusion
Sora
Veo
"""

    response = llm.invoke(prompt)

    return {
        "scene_prompts": response.content
    }


# -------------------------------------------------
# STORYBOARD AGENT
# -------------------------------------------------

def storyboard_node(state: YoutubeState):

    prompt = f"""
You are an expert video director.

Convert the following YouTube script into a storyboard.

SCRIPT:
{state["script"]}

Generate exactly 10 scenes.

Return ONLY a valid JSON array. No extra text, no markdown, no backticks.

Format:
[
  {{
    "scene_number": 1,
    "duration": "7 seconds",
    "narration": "...",
    "visual_description": "..."
  }}
]

Rules:
- Duration should be 5-10 seconds
- Narration should be concise
- Visuals should be cinematic
- Suitable for AI video generation
"""

    response = llm.invoke(prompt)

    return {
        "storyboard": response.content
    }


# -------------------------------------------------
# LTX PROMPT AGENT
# -------------------------------------------------

def ltx_prompt_node(state: YoutubeState):

    prompt = f"""
You are an AI video prompt engineer.

Convert this storyboard into prompts for LTX Video.

Storyboard:

{state["storyboard"]}

For every scene generate:

Scene Number:
LTX Prompt:

Requirements:
- Cinematic
- Camera movement
- Lighting
- Environment
- Subject details
- Realistic
- High quality

Each prompt should be detailed.
"""

    response = llm.invoke(prompt)

    return {
        "ltx_prompts": response.content  # FIX: now stored in separate "ltx_prompts" field
    }


# -------------------------------------------------
# GRAPH
# FIX: removed duplicate node/edge definitions
# FIX: added missing seo, thumbnail, scene nodes
# FIX: correct linear flow
# -------------------------------------------------

builder = StateGraph(YoutubeState)

# Add all nodes (once)
builder.add_node("planner", planner_node)
builder.add_node("research", research_node)
builder.add_node("script", script_node)
builder.add_node("seo", seo_node)
builder.add_node("thumbnail", thumbnail_node)
builder.add_node("scene", scene_node)        # FIX: scene_node now included
builder.add_node("storyboard", storyboard_node)
builder.add_node("ltx_prompts", ltx_prompt_node)

# Add edges (once)
builder.add_edge(START, "planner")
builder.add_edge("planner", "research")
builder.add_edge("research", "script")
builder.add_edge("script", "seo")
builder.add_edge("seo", "thumbnail")
builder.add_edge("thumbnail", "scene")       # FIX: scene added to flow
builder.add_edge("scene", "storyboard")
builder.add_edge("storyboard", "ltx_prompts")
builder.add_edge("ltx_prompts", END)

graph = builder.compile()


# -------------------------------------------------
# SAVE OUTPUTS
# FIX: each file now writes its correct field
# -------------------------------------------------

def save_outputs(result):

    # Create scripts folder if it doesn't exist
    os.makedirs("scripts", exist_ok=True)

    with open("scripts/script.md", "w", encoding="utf-8") as f:
        f.write(result.get("script", ""))

    with open("scripts/seo.txt", "w", encoding="utf-8") as f:
        f.write(result.get("seo", ""))

    with open("scripts/thumbnail.txt", "w", encoding="utf-8") as f:
        f.write(result.get("thumbnail", ""))

    with open("scripts/scenes.txt", "w", encoding="utf-8") as f:
        f.write(result.get("scene_prompts", ""))

    # Save storyboard as JSON
    storyboard_raw = result.get("storyboard", "[]")

    # Remove <think>...</think> block (Qwen model adds this)
    storyboard_raw = re.sub(r"<think>.*?</think>", "", storyboard_raw, flags=re.DOTALL)

    # Remove markdown code fences
    storyboard_raw = storyboard_raw.strip()
    storyboard_raw = storyboard_raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

    try:
        storyboard_json = json.loads(storyboard_raw)
    except json.JSONDecodeError:
        storyboard_json = {"raw": storyboard_raw}

    with open("scripts/storyboard.json", "w", encoding="utf-8") as f:
        json.dump(storyboard_json, f, indent=2)

    with open("scripts/ltx_prompts.txt", "w", encoding="utf-8") as f:
        f.write(result.get("ltx_prompts", ""))


# -------------------------------------------------
# RUN
# FIX: removed duplicate graph.stream() + graph.invoke()
#      now uses only stream() and collects final state
# -------------------------------------------------

if __name__ == "__main__":

    topic = input("Enter Topic: ")

    print("\nRunning Agent Workflow...\n")

    # FIX: single run using stream(), final state collected at end
    final_state = {}

    for event in graph.stream({"topic": topic}):
        node_name = list(event.keys())[0]
        print(f"Completed: {node_name}")
        final_state.update(event[node_name])

    save_outputs(final_state)

    # FIX: safe access using .get() to avoid KeyError crashes
    print("\n" + "=" * 100)
    print("SCRIPT")
    print("=" * 100)
    print(final_state.get("script", "Not generated"))

    print("\n" + "=" * 100)
    print("SEO")
    print("=" * 100)
    print(final_state.get("seo", "Not generated"))

    print("\n" + "=" * 100)
    print("THUMBNAILS")
    print("=" * 100)
    print(final_state.get("thumbnail", "Not generated"))

    print("\n" + "=" * 100)
    print("SCENE PROMPTS")
    print("=" * 100)
    print(final_state.get("scene_prompts", "Not generated"))

    print("\n" + "=" * 100)
    print("STORYBOARD")
    print("=" * 100)
    print(final_state.get("storyboard", "Not generated"))

    print("\n" + "=" * 100)
    print("LTX PROMPTS")
    print("=" * 100)
    print(final_state.get("ltx_prompts", "Not generated"))

    print("\nFiles saved to 'scripts/' folder successfully.")