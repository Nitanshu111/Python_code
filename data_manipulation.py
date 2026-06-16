# import pandas as pd
# df = pd.read_csv(r"C:\Users\Win11 Pro\OneDrive\Desktop\Training\Sleep_health_and_lifestyle_dataset.csv")
# print(df.head())
# print(df.info())
# print(df.describe())

import requests
from bs4 import BeautifulSoup 
import json

# url = "https://www.worldometers.info/coronavirus/"
# response = requests.get(url)

# soup = BeautifulSoup(response.text, 'html.parser')
# table = soup.title.text
# print(table)

# h1 = soup.find("h1")
# print({h1.text})

# p = soup.find("p")
# print({p.text})

# links = soup.find_all("a")

# for link in links:
#     print(link.text)
#     print(link.get("href"))  


url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

quotes = soup.find_all("span",class_="text")
authors = soup.find_all("small",class_="author")

for quotes ,authors in zip(quotes,authors):
    print(f"Quote : {quotes.text}")
    print(f"Author : {authors.text}")
    print("-----------")

data = []
for quotes,authors in zip(quotes,authors):
    data.append({
        "quote": quotes.text,
        "author": authors.text
    })

with open("quotes.json","w") as f:
    json.dump(data,f,indent=4)

print("data saved")