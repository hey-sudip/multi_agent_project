from src.tools.tools import web_search,scrape_url

# output = web_search("What is the capital of west bengal")

# print(output)

result = scrape_url.invoke("https://www.vedantu.com/geography/capital-of-west-bengal")
print(result)