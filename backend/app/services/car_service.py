import pandas as pd
from app.core.config import settings


def load_cars() -> pd.DataFrame:
    df = pd.read_csv(settings.DATA_FILE)
    df["features_list"] = df["features"].fillna("").apply(lambda x: [f.strip().lower() for f in x.split("|") if f.strip()])
    df["brand_lower"] = df["brand"].str.lower()
    df["car_type_lower"] = df["car_type"].str.lower()
    df["fuel_type_lower"] = df["fuel_type"].str.lower()
    df["transmission_lower"] = df["transmission"].str.lower()
    return df