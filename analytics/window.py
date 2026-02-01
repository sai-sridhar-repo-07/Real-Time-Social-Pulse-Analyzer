from collections import deque

class SlidingWindow:
    def __init__(self, size=50):
        self.size = size
        self.buffer = deque(maxlen=size)

    def add(self, sentiment):
        self.buffer.append(sentiment)

    def stats(self):
        total = len(self.buffer)
        if total == 0:
            return {}

        return {
            "positive": self.buffer.count("positive") / total,
            "negative": self.buffer.count("negative") / total,
            "neutral": self.buffer.count("neutral") / total,
            "total": total
        }
