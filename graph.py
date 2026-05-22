from typing_extensions import TypedDict, List
from langgraph.graph import StateGraph, START, END
from nodes import planner, retriever, synthesizer, critic, finalizer

class State(TypedDict):
    query: str
    plan: str
    chunks: List[str]
    draft: str
    critique: str
    final: str

graph = StateGraph(State)

graph.add_node("planner", planner)
graph.add_node("retriever", retriever)
graph.add_node("synthesizer", synthesizer)
graph.add_node("critic", critic)
graph.add_node("finalizer", finalizer)

graph.add_edge(START, "planner")
graph.add_edge("planner", "retriever")
graph.add_edge("retriever", "synthesizer")
graph.add_edge("synthesizer", "critic")
graph.add_edge("critic", "finalizer")
graph.add_edge("finalizer", END)

app = graph.compile()
