import aiohttp, asyncio
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class NewsCollector:
    def __init__(self, sources):
        self.sources = sources
        self.headers = {"User-Agent": "SentinelAI-Kutay"}

    async def fetch(self, session, base):
        items = []
        try:
            async with session.get(base, timeout=10) as r:
                html = await r.text()

            soup = BeautifulSoup(html, "html.parser")
            for a in soup.find_all("a", href=True):
                title = a.get_text(strip=True)
                if not title or len(title) < 30:
                    continue

                items.append({
                    "title": title,
                    "text": title,
                    "url": urljoin(base, a["href"]),
                    "source": base.split("//")[1].split("/")[0],
                    "time": "AZ ÖNCE"
                })
        except:
            pass
        return items

    async def fetch_all(self):
        async with aiohttp.ClientSession(headers=self.headers) as s:
            res = await asyncio.gather(*[self.fetch(s, url) for url in self.sources])
        news = []
        for r in res:
            news.extend(r)
        return news
