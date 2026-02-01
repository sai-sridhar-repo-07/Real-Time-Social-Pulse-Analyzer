from models.baseline.inference import predict_sentiment

TEST_CASES = {
    "BASIC POSITIVE / NEGATIVE": [
        "this product is amazing and works perfectly",
        "worst experience ever totally terrible service",
        "i love the camera and battery life",
        "this is awful and i hate it",
        "excellent quality very satisfied",
    ],

    "MIXED / REALISTIC": [
        "camera is good but battery is terrible",
        "price is high but performance is amazing",
        "the update improved performance but introduced bugs",
        "customer support is slow and disappointing",
        "design looks nice but functionality is poor",
    ],

    "NEWS / NEUTRAL": [
        "ai adoption increases across manufacturing sector",
        "new smartphone launch receives mixed reviews",
        "company announces price hike amid rising costs",
        "government releases new policy guidelines",
        "market trends indicate steady growth",
    ],

    "EDGE CASES": [
        "ok",
        "not bad",
        "could be worse",
        "meh average experience",
        "fine nothing special",
    ],
}


def run_tests():
    print("\n========== SENTIMENT MODEL TEST ==========\n")

    for category, texts in TEST_CASES.items():
        print(f"\n--- {category} ---")
        for text in texts:
            sentiment = predict_sentiment(text)
            print(f"{sentiment.upper():8} | {text}")

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    run_tests()
