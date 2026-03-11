from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from app.agents.tools import file_search_tool

load_dotenv()

conversational_llm = init_chat_model("openai:gpt-4o", temperature=0.5)
conversational_llm = conversational_llm.bind_tools([file_search_tool])
