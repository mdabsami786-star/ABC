import requests
from bs4 import BeautifulSoup

URL="https://www.rit.edu/"
page=requests.get(URL)

with open("page.html","w",encoding="utf-8") as file:
    file.write(page.text)