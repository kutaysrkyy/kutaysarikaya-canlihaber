import time, requests

class FinanceCollector:
    _cache = {}
    _last = 0

    @staticmethod
    def get_live_rates():
        if time.time() - FinanceCollector._last < 15:
            return FinanceCollector._cache

        try:
            r = requests.get(
                "https://api.genelpara.com/embed/para-birimleri.json",
                timeout=5
            ).json()

            data = {
                "USD": r["USD"]["satis"],
                "EUR": r["EUR"]["satis"],
                "ALTIN": r["GA"]["satis"]
            }

            FinanceCollector._cache = data
            FinanceCollector._last = time.time()
            return data
        except:
            return FinanceCollector._cache or {"USD":"N/A","EUR":"N/A","ALTIN":"N/A"}
