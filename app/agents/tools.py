import os
from dotenv import load_dotenv

load_dotenv()

VECTOR_STORE_ID = os.getenv('OPENAI_VECTOR_STORE_ID')

openai_vector_store_ids = [
    VECTOR_STORE_ID
]

file_search_tool = {
    "type": "file_search",
    "vector_store_ids": openai_vector_store_ids
}
