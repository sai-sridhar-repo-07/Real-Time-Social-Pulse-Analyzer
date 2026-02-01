import requests

from models.inference_router import predict_sentiment
from models.aspect_sentiment.extractor import extract_aspect_sentiment

from analytics.window import SlidingWindow
from analytics.aspect_window import AspectWindow
from analytics.trend_detector import TrendDetector
from analytics.anomaly_detector import AnomalyDetector
from analytics.alert_manager import send_alert
from analytics.aspect_alerts import check_aspect_alert

from geo.geo_mapper import map_text_to_region
from geo.geo_window import GeoWindow

BACKEND_URL = "http://127.0.0.1:8000"


def consumer(queue):
    print("🧠 Consumer started (Global + Aspect + Geo Sentiment)")

    global_window = SlidingWindow(size=50)
    aspect_window = AspectWindow(window_size=50)
    geo_window = GeoWindow(window_size=50)

    trend_detector = TrendDetector(threshold=0.4)
    anomaly_detector = AnomalyDetector(spike_ratio=2.0)

    while True:
        event = queue.get()
        if event is None:
            break

        text = event["text"]
        source = event["source"]

        # ---------------- GLOBAL ----------------
        global_sentiment = predict_sentiment(text)
        global_window.add(global_sentiment)
        global_stats = global_window.stats()

        requests.post(
            f"{BACKEND_URL}/update/global",
            json=global_stats,
            timeout=1
        )

        print(f"\n📥 [{source}] GLOBAL={global_sentiment.upper()}")

        # ---------------- GEO ----------------
        region = map_text_to_region(text)
        geo_window.add(region, global_sentiment)
        geo_stats = geo_window.stats(region)

        requests.post(
            f"{BACKEND_URL}/update/geo/{region}",
            json=geo_stats,
            timeout=1
        )

        # ---------------- ASPECT ----------------
        aspect_results = extract_aspect_sentiment(text)

        for aspect, sentiment in aspect_results.items():
            aspect_window.add(aspect, sentiment)
            aspect_stats = aspect_window.stats(aspect)

            requests.post(
                f"{BACKEND_URL}/update/aspect/{aspect}",
                json=aspect_stats,
                timeout=1
            )

            alert = check_aspect_alert(aspect, aspect_stats)
            if alert:
                send_alert(alert, aspect_stats)
