from llm_models import get_llm
from utilities import to_obj
from prompts import (
    WEB_SEARCH_PROMPT_TEMPLATE
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

NUM_SEARCH_QUERIES = 2  # A

web_searches_chain = (
    RunnableLambda(lambda x:  # B
        {
            'assistant_instructions': x['assistant_instructions'],
            'num_search_queries': NUM_SEARCH_QUERIES,
            'user_question': x['user_question']
        }
    )
    | WEB_SEARCH_PROMPT_TEMPLATE
    | get_llm()          # C singleton
    | StrOutputParser()
    | to_obj             # D handles fenced JSON
)

# A Controls how many search queries the LLM generates
# B Injects num_search_queries into the dict before templating
# C get_llm() returns the singleton — no fresh instantiation
# D to_obj now strips markdown fences before JSON parsing