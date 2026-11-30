"""Gold price model: trained once per process and cached."""
import os
from functools import lru_cache

import pandas as pd
from django.conf import settings
from sklearn.ensemble import RandomForestRegressor

FEATURES = ["SPX", "USO", "SLV", "EUR/USD"]
CSV_PATH = os.path.join(settings.BASE_DIR, "static", "gld_price_data.csv")


@lru_cache(maxsize=1)
def get_model():
    data = pd.read_csv(CSV_PATH)
    model = RandomForestRegressor(n_estimators=100, random_state=2, n_jobs=-1)
    model.fit(data[FEATURES], data["GLD"])
    return model


def predict_price(spx, uso, slv, eur):
    row = pd.DataFrame([[spx, uso, slv, eur]], columns=FEATURES)
    return float(get_model().predict(row)[0])
