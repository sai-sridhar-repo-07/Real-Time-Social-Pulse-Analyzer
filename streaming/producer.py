import time
import pandas as pd

def producer(queue, delay=1.0):
    df = pd.read_csv("data/clean_data.csv")

    print(f"🚀 Producer started with {len(df)} messages")

    for _, row in df.iterrows():
        event = {
            "text": row["clean_text"],
            "source": row["source"],
            "timestamp": row["timestamp"]
        }

        queue.put(event)
        print(f"📤 Produced: {event['text'][:50]}...")

        time.sleep(delay)

    print("✅ Producer finished")
