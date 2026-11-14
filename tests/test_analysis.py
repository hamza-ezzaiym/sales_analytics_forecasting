import pandas as pd
from src.analysis import prepare_data, calculate_kpis

def test_cleaning_and_kpis():
    df = pd.DataFrame({"order_id":["A","A","B"],"order_date":["2024-01-01"]*3,
      "region":["Nord"]*3,"category":["Maison"]*3,"product":["Lampe"]*3,
      "units":[2,2,1],"unit_price":[10,10,20]})
    clean = prepare_data(df)
    assert len(clean) == 2
    assert calculate_kpis(clean)["revenue_total"] == 40.0
