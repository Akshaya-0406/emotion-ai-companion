class ResponseGen:
    def __init__(self):
        # Base responses for different emotions
        self.templates = {
            "joy": "I'm really happy to hear that you're feeling good! 💛",
            "happy": "That's wonderful! It sounds like you're in a positive space. 😊",
            "calm": "It's nice that you're feeling calm. 🌿",
            "sad": "I'm sorry you're feeling low. You're not alone in this. 💙",
            "anger": "It seems like you're really frustrated or angry. That's valid. 🔥",
            "angry": "It seems like you're really frustrated or angry. That's valid. 🔥",
            "fear": "It sounds like you're feeling worried or scared. That can be really tough. 🫂",
            "surprise": "Wow, that sounds unexpected! 😮",
            "neutral": "Thank you for sharing how you feel. 💬",
        }

    def _normalize_emotion(self, emotion: str) -> str:
        if not emotion:
            return "neutral"
        emotion = emotion.lower()

        # Map some variations / labels to our keys
        mapping = {
            "joy": "joy",
            "happiness": "happy",
            "contentment": "calm",
            "calmness": "calm",
            "sadness": "sad",
            "anger": "angry",
            "fear": "fear",
            "surprise": "surprise",
            "neutral": "neutral",
        }

        return mapping.get(emotion, emotion if emotion in self.templates else "neutral")

    def generate(self, emotion: str, context: str | None = None) -> str:
        emotion_key = self._normalize_emotion(emotion)
        base = self.templates.get(emotion_key, self.templates["neutral"])

        if context:
            extra = (
                "\n\nI hear you saying: "
                f"“{context[:200]}”"
                "\nThank you for opening up to me. 💌"
            )
        else:
            extra = "\n\nIf you’d like, you can share more about what’s going on."

        return base + extra
