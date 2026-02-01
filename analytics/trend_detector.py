class TrendDetector:
    def __init__(self, threshold=0.4):
        self.threshold = threshold

    def check(self, stats):
        if not stats:
            return None

        if stats.get("negative", 0) >= self.threshold:
            return "NEGATIVE_TREND"

        return None
