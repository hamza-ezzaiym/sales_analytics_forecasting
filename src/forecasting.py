import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

def forecast_monthly(monthly, horizon=3):
    if len(monthly) < 3:
        raise ValueError("Au moins trois mois sont nécessaires.")
    data = monthly.sort_values("month").reset_index(drop=True)
    x = np.arange(len(data)).reshape(-1, 1)
    model = LinearRegression().fit(x, data["revenue"])
    future_x = np.arange(len(data), len(data)+horizon).reshape(-1, 1)
    last = pd.Period(data.iloc[-1]["month"], freq="M")
    months = [(last+i).strftime("%Y-%m") for i in range(1, horizon+1)]
    return pd.DataFrame({"month": months, "predicted_revenue": np.maximum(model.predict(future_x), 0).round(2)})
