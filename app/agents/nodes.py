from langchain_core.messages import SystemMessage, AIMessage
from app.agents.state import State
from app.agents.llms import conversational_llm
from app.agents.prompts import CONVERSATIONAL_SYSTEM_PROMPT


def conversational_node(state: State):
    system = CONVERSATIONAL_SYSTEM_PROMPT
    if state.get("customer_name"):
        system += f"\nEl cliente se llama {state['customer_name']}"
    messages = state["messages"]
    latest_messages = messages[-15:]

    response = conversational_llm.invoke(
        [SystemMessage(content=system)] + latest_messages
    )

    # Extraer texto plano para compatibilidad con LangGraph Studio
    content = response.content
    if isinstance(content, list):
        text = next((b["text"] for b in content if isinstance(b, dict) and b.get("type") == "text"), "")
        response = AIMessage(content=text)

    return {"messages": [response]}
