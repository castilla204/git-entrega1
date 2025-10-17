from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from app.agents.nodes import AgentNodes
from app.agents.state import AgentState
from app.config import Settings
from app.rag.store import VectorStore


def build_graph(store: VectorStore, settings: Settings):
    nodes = AgentNodes(store, settings)

    graph = StateGraph(AgentState)
    graph.add_node("researcher", nodes.researcher)
    graph.add_node("synthesizer", nodes.synthesizer)
    graph.add_node("critic", nodes.critic)

    graph.add_edge(START, "researcher")
    graph.add_edge("researcher", "synthesizer")
    graph.add_edge("synthesizer", "critic")
    graph.add_edge("critic", END)

    return graph.compile()
