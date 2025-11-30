from transformers import AutoModelForSequenceClassification, AutoTokenizer, pipeline


class TextEmotion:
    def __init__(self):
        # You can change the model if you want
        model_name = "j-hartmann/emotion-english-distilroberta-base"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.pipe = pipeline(
            "text-classification",
            model=self.model,
            tokenizer=self.tokenizer,
            return_all_scores=False,
        )

    def predict(self, text: str):
        text = text.strip()
        if not text:
            return {"label": "neutral", "score": 1.0}

        result = self.pipe(text, truncation=True)[0]
        # result: {'label': 'joy', 'score': 0.98}
        return {"label": result["label"].lower(), "score": float(result["score"])}
