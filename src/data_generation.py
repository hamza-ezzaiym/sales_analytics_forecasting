import numpy as np
import pandas as pd
from pathlib import Path

def generate_sales(n=2500, seed=42):
    """Génère des commandes synthétiques reproductibles."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")
    categories = ["Électronique", "Maison", "Sport"]
    products = {"Électronique": ["Casque", "Clavier", "Écran"],
                "Maison": ["Lampe", "Chaise", "Rangement"],
                "Sport": ["Gourde", "Haltères", "Tapis de yoga"]}
    category = rng.choice(categories, n)
    return pd.DataFrame({
        "order_id": [f"ORD-{i:05d}" for i in range(n)],
        "order_date": rng.choice(dates, n),
        "region": rng.choice(["Nord", "Sud", "Est", "Ouest"], n),
        "category": category,
        "product": [rng.choice(products[c]) for c in category],
        "units": rng.integers(1, 6, n),
        "unit_price": np.round(rng.uniform(12, 250, n), 2)
    })

def save_sales(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df = generate_sales()
    df["revenue"] = df["units"] * df["unit_price"]
    df.to_csv(path, index=False)
