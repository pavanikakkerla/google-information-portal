import requests
from bs4 import BeautifulSoup

url = "https://html.duckduckgo.com/html/?q=Artificial+Intelligence"

response = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

soup = BeautifulSoup(response.text, "html.parser")

links = soup.find_all("a")

print("Total links:", len(links))

for link in links[:30]:
    print(link.get("href"))
    print(link.get_text(strip=True))
    print("-" * 50)