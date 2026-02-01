class AnomalyDetector:
    def __init__(self, spike_ratio=2.0):
        self.prev_negative = 0.0
        self.spike_ratio = spike_ratio

    def check(self, stats):
        current = stats.get("negative", 0)

        if self.prev_negative > 0 and current / self.prev_negative >= self.spike_ratio:
            self.prev_negative = current
            return "NEGATIVE_SPIKE"

        self.prev_negative = current
        return None
