from urllib import response
import requests
from bs4 import BeautifulSoup

def get_content(URL):
    try:
        response=requests.get(URL)
        return response
    except:
        print(f"URL {URL} didnt work")
        return None

def parse_content(response):
    soup=BeautifulSoup(response.content, "html.parser")
    print(soup.title.string)
    quote = soup.find("div", class_="quote")
    print(quote.find("span", class_="text").text)
    print(quote.find("small", class_="author").text)
    print([t.text for t in quote.find_all("a", class_="tag")])

def main():
    response=get_content("http://quotes.toscrape.com/")

if __name__=="__main__":
    main()
