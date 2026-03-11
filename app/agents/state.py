from langgraph.graph import MessagesState


class State(MessagesState):
    """Shared state passed between nodes in the LangGraph graph."""

    customer_name: str
    customer_phonenumber: str

