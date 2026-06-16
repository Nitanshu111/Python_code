import requests
from bs4 import BeautifulSoup
url = "https://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

quotes = soup.find_all("span",class_="text")
authors = soup.find_all("small",class_="author")

for quotes ,authors in zip(quotes,authors):
    if authors.text == "Albert Einstein":
     print(f"Quote : {quotes.text}")
     print(f"Author : {authors.text}")
    