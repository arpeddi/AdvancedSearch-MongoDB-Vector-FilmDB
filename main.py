from data_mgnt.ingestion.main import execute_ingestion
from data_mgnt.indexing.main import execute_indexing
from data_mgnt.search.main import perform_llm_search
import sys

def invoke_app(usecase:str='undefined'):
    if usecase == 'ingestion':
        execute_ingestion()
    if usecase == 'indexing':
        execute_indexing()
    if usecase == 'search':
        perform_llm_search()






if __name__ == '__main__':
    if len(sys.argv) > 1:
        argValue = sys.argv[1]
    else:
        argValue = 'undefined'
    invoke_app(argValue)