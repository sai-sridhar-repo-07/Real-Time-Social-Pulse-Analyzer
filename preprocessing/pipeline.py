from preprocessing.cleaner import clean_text
from preprocessing.tokenizer import tokenize
from preprocessing.normalizer import lemmatize

def preprocess_text(text: str) -> str:
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    lemmas = lemmatize(tokens)
    return " ".join(lemmas)
