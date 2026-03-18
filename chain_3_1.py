from web_searching import web_search
from langchain_core.runnables import RunnableLambda

NUM_SEARCH_RESULTS_PER_QUERY = 3  # A

search_result_urls_chain = (
    RunnableLambda(lambda x:  # B
        [
            {
                'result_url': url,
                'search_query': x['search_query'],
                'user_question': x['user_question']
            }
            for url in web_search(
                web_query=x['search_query'],
                num_results=NUM_SEARCH_RESULTS_PER_QUERY
            )
        ]
    )
)

# A Number of URLs to retrieve per search query
# B web_search now uses a shared DDG instance with retry/backoff,
#   so transient DDG throttling errors are handled automatically