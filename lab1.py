import requests 
from bs4 import BeautifulSoup
import sys

def getHTML(url):
    header = {
        "User-Agent" : "Mozilla"
    }
    response = requests.get(url,headers=header)
    return response.text
def parser(html):
    soup = BeautifulSoup(html,"html.parser")
    # extract body title anchortag
    # title extract
    title = ""
    if soup.title:
        title = soup.title.string
    body = ""
    if soup.body:
        body = soup.body.get_text()
    cleanedBody = ""
    for char in body:
        if char.isalnum():
            cleanedBody += char
        else:
            cleanedBody += " "
    # now find anchor tag
    links = []
    for tag in soup.find_all("a"):
        href = tag.get("href")
        if href:
            links.append(href)
            
    return title,cleanedBody,links

url1 = sys.argv[1]
html = getHTML(url1)
title, body, links = parser(html)


print("__title__")
print(title)
print()
print("__body__")
print(body)
print()
print("__links__")
print(links)
print()


