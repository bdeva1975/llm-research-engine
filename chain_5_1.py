from llm_models import get_llm
from prompts import RESEARCH_REPORT_PROMPT_TEMPLATE
from chain_1_2 import assistant_instructions_chain
from chain_2_1 import web_searches_chain
from chain_3_1 import search_result_urls_chain
from chain_4_1 import search_result_text_and_summary_chain

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda


def _merge_url_summaries(summary_lists: list) -> dict:
    flat = [item for sublist in summary_lists for item in sublist]
    return {
        'research_summary': '\n\n'.join([i['summary'] for i in flat]),
        'user_question': flat[0]['user_question'] if flat else ''
    }


search_and_summarization_chain = (
    search_result_urls_chain
    | search_result_text_and_summary_chain
)

web_research_chain = (
    assistant_instructions_chain
    | web_searches_chain
    | search_and_summarization_chain.map()
    | RunnableLambda(_merge_url_summaries)
    | RESEARCH_REPORT_PROMPT_TEMPLATE
    | get_llm()
    | StrOutputParser()
)