from langgraph.graph import StateGraph, START, END
from app.agents.state import State
from app.agents.nodes import conversational_node


graph = StateGraph(State)

# added nodes
graph.add_node("conversational_node", conversational_node)

# added edges
graph.add_edge(START, "conversational_node")
graph.add_edge("conversational_node", END)

compiled = graph.compile()
