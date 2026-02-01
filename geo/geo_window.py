from collections import defaultdict, deque

class GeoWindow:
    def __init__(self, window_size=50):
        self.window_size = window_size
        self.buffers = defaultdict(lambda: deque(maxlen=window_size))

    def add(self, region, sentiment):
        self.buffers[region].append(sentiment)

    def stats(self, region):
        data = self.buffers.get(region, [])
        total = len(data)
        if total == 0:
            return {}

        return {
            "positive": data.count("positive") / total,
            "negative": data.count("negative") / total,
            "neutral": data.count("neutral") / total,
            "total": total
        }
