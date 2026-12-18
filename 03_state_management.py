from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class MyState(TypedDict):
    raw_input : str
    step_one_result : str
    score : int

def step_one(state: MyState) -> dict:
    value = state['raw_input'].strip()
    return {"step_one_result" : value}

def step_two(state: MyState) -> dict:
    length = len(state['step_one_result'])
    return {"score" : length}

graph = StateGraph(MyState)

graph.add_node("step_one", step_one)
graph.add_node("step_two", step_two)

graph.add_edge(START, step_one)
graph.add_edge(step_one, step_two)
graph.add_edge(step_two, END)

app = graph.compile()