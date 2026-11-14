import pandas as pd

def prepare_data(df):
    required = {"order_id","order_date","region","category","product","units","unit_price"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Colonnes manquantes : {sorted(missing)}")
    data = df.copy()
    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    data["units"] = pd.to_numeric(data["units"], errors="coerce")
    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")
    data = data.dropna(subset=["order_date","units","unit_price"])
    data = data[(data["units"] > 0) & (data["unit_price"] >= 0)]
    data = data.drop_duplicates("order_id")
    data["revenue"] = (data["units"] * data["unit_price"]).round(2)
    data["month"] = data["order_date"].dt.to_period("M").astype(str)
    return data

def calculate_kpis(df):
    if df.empty:
        raise ValueError("Aucune donnée exploitable.")
    return {
        "revenue_total": round(float(df.revenue.sum()), 2),
        "orders_count": int(df.order_id.nunique()),
        "units_sold": int(df.units.sum()),
        "average_order_value": round(float(df.groupby("order_id").revenue.sum().mean()), 2)
    }

def aggregate_data(df):
    return {
        "monthly": df.groupby("month", as_index=False).agg(revenue=("revenue","sum"), orders=("order_id","nunique")),
        "category": df.groupby("category", as_index=False).agg(revenue=("revenue","sum"), units=("units","sum")),
        "region": df.groupby("region", as_index=False).agg(revenue=("revenue","sum"), orders=("order_id","nunique"))
    }
