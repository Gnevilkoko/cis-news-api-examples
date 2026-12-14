#!/bin/sh
# Russian currency/ruble news as JSON with curl + jq.
# API: https://news.scan-dish.tech/en/ (topics: economy/currency, tech/ai, ...; regions: RU-MOW, RU-TA, ...)
curl -s -H "X-Api-Key: $NEWS_API_KEY" \
  'https://news.scan-dish.tech/api/v1/news?country=RU&topic=economy/currency&dedup=true&limit=20' \
  | jq -r '.items[] | "\(.publishedAt)  \(.headline)\n  \(.url)"'
