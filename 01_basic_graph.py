from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    question : str
    answer : str
    loop_count : int

def node_a(state : State) -> dict:
    # TODO: question ko uppercase karo, loop_count = 0 set karo
    return {
        "question" : state["question"].upper(),
        "loop_count": 0
    }

def node_b(state: State) -> dict:
    # TODO: answer banao, format: f"Processed: {question}"
    return {
        "answer": f"Processed: {state["question"]}",
    }

def node_c(state: State) -> dict:
    # TODO: loop_count ko 1 badhao
    return {
        "loop_count": state["loop_count"] + 1,
    }

def build_graph():
    graph = StateGraph(State)
    
    graph.add_node("node_a", node_a)
    graph.add_node("node_b", node_b)
    graph.add_node("node_c", node_c)

    # edges
    graph.add_edge(START, "node_a")
    graph.add_edge("node_a", "node_b")
    graph.add_edge("node_b", "node_c")
    graph.add_edge("node_c", END)
    
    return graph.compile()
    
if __name__ == "__main__":
    app = build_graph()

    initial = {"question": "hello langgraph", "answer": "", "loop_count": 0}

    print("--- invoke ---")
    print(app.invoke(initial))

    print("--- stream (har node ke baad ka state) ---")
    for chunk in app.stream(initial):
        print(chunk)