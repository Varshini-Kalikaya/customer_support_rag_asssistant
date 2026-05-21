from langgraph.graph import StateGraph, END
from src.graph.nodes import retrieve_node, generate_node, output_node, escalate_node
from src.graph.edges import routing_decision

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("retrieve", retrieve_node)
    graph.add_node("generate", generate_node)
    graph.add_node("output", output_node)
    graph.add_node("escalate", escalate_node)

    graph.add_edge("retrieve", "generate")

    graph.add_conditional_edges(
        "generate",
        routing_decision,
        {
            "output": "output",
            "escalate": "escalate"
        }
    )

    graph.add_edge("output", END)
    graph.add_edge("escalate", END)
    graph.set_entry_point("retrieve")

    app = graph.compile()
    print("[Graph] Workflow ready.")
    return app