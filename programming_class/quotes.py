import requests
import time

from bs4 import BeautifulSoup
url = "http://quotes.toscrape.com/"
response = requests.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.content, "html.parser")
print(soup.title.string)
print(len(soup.find_all("div", class_="quote")))
quote = soup.find("div", class_="quote")
print(quo       te.find("span", class_="text").text)
print(quote.find("small", class_="author").text)
print([t.text for t in quote.find_all("a", class_="tag")])
quotes = []
for q in soup.find_all("div", class_="quote"):
 quotes.append({
 "text": q.find("span", class_="text").text,
 "author": q.find("small", class_="author").text,
 "tags": [t.text for t in q.find_all("a", class_="tag")],
 })
for item in quotes[:3]:
 print(f'{item["author"]}: {item["text"][:40]}...')
 link = soup.select_one("li.next a")  # a CSS selector
 print(link["href"])
 while link is not None:
     url = "http://quotes.toscrape.com" + link["href"]
     soup = BeautifulSoup(requests.get(url, timeout=10).content,
                          "html.parser")
     # ... collect this page as above ...
     link = soup.select_one("li.next a")
     time.sleep(1)