class AIAnalyzer:
    @staticmethod
    def process_sentiment(text):
        text = text.lower()
        pos = ["artış","rekor","büyüme","kazanç","güçlü"]
        neg = ["kriz","düşüş","zam","risk","kayıp"]

        score = sum(w in text for w in pos) - sum(w in text for w in neg)

        status = "NEUTRAL"
        if score > 0: status = "POSITIVE"
        if score < 0: status = "NEGATIVE"

        return {"score": score, "status": status}
