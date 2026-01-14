import time, threading, asyncio
from flask import Flask, render_template
from flask_socketio import SocketIO
from collectors.news_collector import NewsCollector
from collectors.finance_collector import FinanceCollector
from processor.analyzer import AIAnalyzer
from news_cache import is_new

app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading")

SOURCES = [
 "https://www.bloomberght.com/son-dakika",
 "https://www.ntv.com.tr/ekonomi",
 "https://www.trthaber.com/sondakika/"
]

@app.route("/")
def index():
    return render_template(
        "index.html",
        rates=FinanceCollector.get_live_rates(),
        time=time.strftime("%H:%M:%S")
    )

def news_loop():
    async def loop():
        while True:
            col = NewsCollector(SOURCES)
            news = await col.fetch_all()
            for n in news:
                if is_new(n):
                    n.update(AIAnalyzer.process_sentiment(n["text"]))
                    socketio.emit("news", n)
                    break
            await asyncio.sleep(8)
    asyncio.run(loop())

def rate_loop():
    while True:
        socketio.emit("rates", FinanceCollector.get_live_rates())
        time.sleep(15)

@socketio.on("connect")
def start():
    threading.Thread(target=news_loop, daemon=True).start()
    threading.Thread(target=rate_loop, daemon=True).start()

if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000, debug=True)
