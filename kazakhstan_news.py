"""Fetch latest Kazakhstan news as JSON (Python, no dependencies).
API: https://news.scan-dish.tech/en/  (783 sources, 15 countries, 24h free trial)
No key yet? Free hourly RSS/JSON without a key: https://gnevilkoko.github.io/cis-news-today/kz.json
"""
import json, urllib.request

KEY = "YOUR_API_KEY"
url = "https://news.scan-dish.tech/api/v1/news?country=KZ&dedup=true&limit=20"
req = urllib.request.Request(url, headers={"X-Api-Key": KEY})
for item in json.load(urllib.request.urlopen(req))["items"]:
    print(item["publishedAt"], item["source"]["title"], "|", item["headline"])
    print("  ", item["url"])
