from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
from src.data_generation import save_sales
from src.analysis import prepare_data, calculate_kpis, aggregate_data
from src.forecasting import forecast_monthly

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT/"data", ROOT/"outputs"

def main():
    save_sales(DATA/"sales.csv")
    df = prepare_data(pd.read_csv(DATA/"sales.csv"))
    OUT.mkdir(exist_ok=True)
    (OUT/"kpis.json").write_text(json.dumps(calculate_kpis(df), indent=2), encoding="utf-8")
    tables = aggregate_data(df)
    for name, table in tables.items():
        table.to_csv(OUT/f"{name}.csv", index=False)
    prediction = forecast_monthly(tables["monthly"])
    prediction.to_csv(OUT/"forecast.csv", index=False)
    plt.figure(figsize=(10,5))
    plt.plot(tables["monthly"]["month"], tables["monthly"]["revenue"], label="Historique")
    plt.plot(prediction["month"], prediction["predicted_revenue"], marker="o", label="Prévision")
    plt.xticks(rotation=60); plt.ylabel("Chiffre d'affaires"); plt.legend(); plt.tight_layout()
    (OUT/"figures").mkdir(exist_ok=True)
    plt.savefig(OUT/"figures"/"sales_forecast.png", dpi=150); plt.close()
    print(f"Terminé : {OUT}")

if __name__ == "__main__":
    main()
