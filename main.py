from src.tools.tools import web_search, scrape_url
from rich import print


result = web_search.invoke('latest news on ai')
print(result)