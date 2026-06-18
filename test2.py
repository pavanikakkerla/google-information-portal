import requests
from bs4 import BeautifulSoup

url = "https://html.duckduckgo.com/html/?q=Artificial+Intelligence"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.prettify()[:5000])