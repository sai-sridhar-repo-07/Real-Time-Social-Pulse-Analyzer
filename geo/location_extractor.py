import re

KNOWN_LOCATIONS = {
    "india": ["india", "bharat"],
    "south india": ["hyderabad", "bangalore", "chennai", "kochi"],
    "north india": ["delhi", "noida", "gurgaon"],
    "usa": ["usa", "united states", "new york", "california"],
    "europe": ["uk", "london", "germany", "france"]
}

def extract_location(text: str):
    text = text.lower()

    for region, keywords in KNOWN_LOCATIONS.items():
        for kw in keywords:
            if re.search(rf"\b{kw}\b", text):
                return region

    return "unknown"
