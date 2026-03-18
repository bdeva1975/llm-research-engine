from llm_models import get_llm
from utilities import to_obj
from prompts import (
    ASSISTANT_SELECTION_PROMPT_TEMPLATE,
)
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

assistant_instructions_chain = (  # A
    {'user_question': RunnablePassthrough()}
    | ASSISTANT_SELECTION_PROMPT_TEMPLATE
    | get_llm()          # B returns the singleton instance
    | StrOutputParser()
    | to_obj             # C parses JSON — now also strips markdown fences
)

# A Takes a plain question string and wraps it into the expected dict key
# B get_llm() now returns a singleton — no new object created on each call
# C to_obj now handles ```json fenced responses from the LLM