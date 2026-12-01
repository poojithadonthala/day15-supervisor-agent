
import os
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END

# Load the existing Gemini API key
env_path = Path.home() / "Documents" / "day14_agents" / ".env"
load_dotenv(env_path)

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found in the existing .env file.")

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)
def get_text(prompt):
    content = llm.invoke(prompt).content

    if isinstance(content, list):
        return "\n".join(
            block["text"]
            for block in content
            if isinstance(block, dict) and "text" in block
        ).strip()

    return str(content).strip()

# Shared information passed between agents
class AgentState(TypedDict):
    task: str
    route: str
    research_result: str
    math_result: str
    final_result: str


# 1. Supervisor: decides which worker is needed
def supervisor(state: AgentState):
    prompt = f"""
    Decide which worker should handle this task.

    Task: {state['task']}

    Available workers:
    - researcher: for research and explanation
    - math: for calculations
    - both: when both research and calculations are needed

    Reply with exactly one word:
    researcher, math, or both.
    """

    response = get_text(prompt).lower()

    if "both" in response:
        route = "both"
    elif "math" in response:
        route = "math"
    else:
        route = "researcher"

    print(f"Supervisor selected: {route}")
    return {"route": route}


# 2. Research specialist
def researcher(state: AgentState):
    print("Researcher is working...")

    prompt = f"""
    Answer the research question clearly and briefly:

    {state['task']}
    """

    result = get_text(prompt)
    return {"research_result": result}


# 3. Math specialist
def math_worker(state: AgentState):
    print("Math worker is working...")

    prompt = f"""
    Solve the calculation in this task.
    Show the formula and steps clearly.
    Do not invent missing values.

    Task: {state['task']}
    """

    result = get_text(prompt)
    return {"math_result": result}


# Choose the worker after supervisor decision
def choose_worker(state: AgentState):
    return state["route"]


# After research, check whether math is also needed
def after_research(state: AgentState):
    if state["route"] == "both":
        return "math"
    return "combine"


# 4. Combine the results
def combine_results(state: AgentState):
    parts = []

    if state["research_result"]:
        parts.append("RESEARCH RESULT:\n" + state["research_result"])

    if state["math_result"]:
        parts.append("MATH RESULT:\n" + state["math_result"])

    final = "\n\n".join(parts)
    return {"final_result": final}


# Build the LangGraph workflow
graph = StateGraph(AgentState)

graph.add_node("supervisor", supervisor)
graph.add_node("researcher", researcher)
graph.add_node("math", math_worker)
graph.add_node("combine", combine_results)

graph.set_entry_point("supervisor")

graph.add_conditional_edges(
    "supervisor",
    choose_worker,
    {
        "researcher": "researcher",
        "math": "math",
        "both": "researcher"
    }
)

graph.add_conditional_edges(
    "researcher",
    after_research,
    {
        "math": "math",
        "combine": "combine"
    }
)

graph.add_edge("math", "combine")
graph.add_edge("combine", END)

app = graph.compile()


# Test the supervisor with three prompts
test_prompts = [
    "Explain three practical uses of machine learning in education.",

    "Calculate compound interest on 10000 rupees at 5% annually for 2 years, compounded annually.",

    "Explain the benefits of AI in healthcare and calculate the percentage increase from 200 cases to 250 cases."
]

for number, prompt in enumerate(test_prompts, start=1):
    print("\n" + "=" * 55)
    print(f"TEST {number}: {prompt}")

    initial_state = {
        "task": prompt,
        "route": "",
        "research_result": "",
        "math_result": "",
        "final_result": ""
    }

    result = app.invoke(initial_state)

    if result["route"] == "both":
        print("Workers used: Researcher + Math")
    else:
        print(f"Worker used: {result['route']}")

    print("\nFINAL ANSWER:")
    print(result["final_result"])
