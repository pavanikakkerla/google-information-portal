import requests

r = requests.get(
    "https://html.duckduckgo.com/html/?q=Artificial+Intelligence",
    headers={"User-Agent": "Mozilla/5.0"}
)

print(r.status_code)
print(r.text[:500])