from collections import defaultdict, deque

class AspectWindow:
    def __init__(self, window_size=50):
        self.window_size = window_size
        self.buffers = defaultdict(lambda: deque(maxlen=window_size))

    def add(self, aspect, sentiment):
        self.buffers[aspect].append(sentiment)

    def stats(self, aspect):
        data = self.buffers.get(aspect, [])
        total = len(data)
        if total == 0:
            return {}

        return {
            "positive": data.count("positive") / total,
            "negative": data.count("negative") / total,
            "neutral": data.count("neutral") / total,
            "total": total
        }
