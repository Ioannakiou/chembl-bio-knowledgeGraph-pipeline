import pandas as pd
from src.transform.build_graph_tables import clean_text_columns


def test_clean_text_columns_strips_spaces():
    df = pd.DataFrame({"drug_name": [" Imatinib ", " Gefitinib "]})

    cleaned = clean_text_columns(df)

    assert cleaned["drug_name"].tolist() == ["Imatinib", "Gefitinib"]
