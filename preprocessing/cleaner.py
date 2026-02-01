import re
import emoji

def clean_text(text: str) -> str:
    text = text.lower()

    # remove urls
    text = re.sub(r"http\S+|www\S+", "", text)

    # remove mentions
    text = re.sub(r"@\w+", "", text)

    # remove hashtag symbol (keep word)
    text = re.sub(r"#", "", text)

    # remove emojis
    text = emoji.replace_emoji(text, replace="")

    # remove special characters
    text = re.sub(r"[^a-z\s]", "", text)

    # remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
