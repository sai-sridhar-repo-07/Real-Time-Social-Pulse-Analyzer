import os
import pandas as pd
from pandas.errors import EmptyDataError

DATA_DIR = "data/raw"

def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(path):
        print(f"⚠️ Skipping missing file: {filename}")
        return None

    # File exists but is empty
    if os.path.getsize(path) == 0:
        print(f"⚠️ Skipping empty file: {filename}")
        return None

    try:
        return pd.read_csv(path)
    except EmptyDataError:
        print(f"⚠️ Skipping unreadable/empty CSV: {filename}")
        return None
