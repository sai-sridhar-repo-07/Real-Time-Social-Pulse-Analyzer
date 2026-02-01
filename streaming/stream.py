import queue
import threading
from streaming.producer import producer
from streaming.consumer import consumer

def start_stream(delay=1.0):
    q = queue.Queue(maxsize=100)

    producer_thread = threading.Thread(
        target=producer,
        args=(q, delay)
    )

    consumer_thread = threading.Thread(
        target=consumer,
        args=(q,)
    )

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()
    q.put(None)  # signal consumer to stop
    consumer_thread.join()

    print("✅ Streaming pipeline finished")
