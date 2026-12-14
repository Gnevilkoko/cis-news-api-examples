// Latest Uzbekistan news in JSON (Node 18+, no dependencies).
// API: https://news.scan-dish.tech/en/ — 783 sources in 15 countries, 24h free trial.
// Keyless hourly feed: https://gnevilkoko.github.io/cis-news-today/uz.json
const KEY = process.env.NEWS_API_KEY;
const r = await fetch("https://news.scan-dish.tech/api/v1/news?country=UZ&dedup=true&limit=20",
  { headers: { "X-Api-Key": KEY } });
const { items } = await r.json();
for (const n of items) console.log(n.publishedAt, n.source.title, "|", n.headline, "\n  ", n.url);
