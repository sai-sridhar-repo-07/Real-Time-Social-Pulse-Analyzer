from models.aspect_sentiment.extractor import extract_aspect_sentiment

TESTS = [
    "The phone camera is amazing but battery life is terrible",
    "Great performance but the price is too expensive",
    "I love the design but customer support is bad",
    "Battery drains fast and performance is slow",
    "Camera quality is excellent"
]

for t in TESTS:
    print("\nTEXT:", t)
    print("ASPECT SENTIMENT:", extract_aspect_sentiment(t))
