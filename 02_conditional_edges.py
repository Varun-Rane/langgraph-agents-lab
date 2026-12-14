from typing import TypedDict
from langgraph.graph import StateGraph, START, END
import random

class State(TypedDict):
    question: str
    answer: str
    quality: int
    revisions: int

def writer(state: State) -> dict:
    return{
        "answer" : f"LangGraph builds stateful agent workflows for: {state['question']}",
    }

def checker(state: State) -> dict:
    return {
        "quality" : random.randint(40, 95),
    }

def refiner(state: State) -> dict:
    return {
        "revisions" : state["revisions"] + 1,
        "answer" : f"[refined] {state['answer']}",
    }

def route(state: State) -> str:
    if state["quality"] >= 70 or state["revisions"] >= 2:
        return END
    return "refiner"

def build_graph():
    graph = StateGraph(State)

    # 1. Add the 3 nodes
    graph.add_node("writer", writer)
    graph.add_node("checker", checker)
    graph.add_node("refiner", refiner)

    # 2. Fixed edges
    graph.add_edge(START, "writer")
    graph.add_edge("writer", "checker")
    graph.add_edge("refiner", "checker")

    # 3. Conditional edge after checker
    graph.add_conditional_edges("checker", route)

    return graph.compile()


if __name__ == "__main__":
    app = build_graph()
    initial = {"question": "Explain LangGraph in one line", "answer": "", "quality": 0, "revisions": 0}

    for chunk in app.stream(initial):
        print(chunk)

    final = app.invoke(initial)
    print(f"Final answer: {final['answer']}")
    print(f"Quality: {final['quality']} | Revisions: {final['revisions']}")

