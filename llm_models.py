from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # A
openai_api_key = os.getenv("OPENAI_API_KEY")  # B

_llm_instance = None  # C

def get_llm():  # D
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = ChatOpenAI(
            openai_api_key=openai_api_key,
            model_name="gpt-5-nano"
        )
    return _llm_instance

# A Load environment variables from .env file
# B Get the OpenAI API key from environment variables
# C Module-level singleton — created only once
# D Return the shared instance; instantiate on first call only