from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


REQUIRED_COLUMNS = [
    "molecule_chembl_id",
    "target_chembl_id",
    "mechanism_of_action",
    "action_type",
    "max_phase",
]


def clean_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].fillna("").astype(str).str.strip()
    return df


def validate_columns(df: pd.DataFrame) -> None:
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def build_graph_tables() -> None:
    input_path = RAW_DIR / "chembl_mechanisms_raw.csv"

    if not input_path.exists():
        raise FileNotFoundError(f"Missing file: {input_path}")

    df = pd.read_csv(input_path)
    validate_columns(df)
    df = clean_text_columns(df)

    # Keep only rows with drug and target identifiers
    df = df[
        (df["molecule_chembl_id"] != "")
        & (df["target_chembl_id"] != "")
    ].copy()

    drugs = (
        df[["molecule_chembl_id", "max_phase"]]
        .drop_duplicates()
        .rename(
            columns={
                "molecule_chembl_id": "drug_id",
                "max_phase": "drug_max_phase",
            }
        )
    )
    drugs["drug_name"] = drugs["drug_id"]

    targets = (
        df[["target_chembl_id"]]
        .drop_duplicates()
        .rename(
            columns={
                "target_chembl_id": "target_id",
                "target_pref_name": "target_name",
            }
        )
    )
    targets["target_name"] = targets["target_id"]

    drug_target_edges = (
        df[
            [
                "molecule_chembl_id",
                "target_chembl_id",
                "mechanism_of_action",
                "action_type",
            ]
        ]
        .drop_duplicates()
        .rename(
            columns={
                "molecule_chembl_id": "drug_id",
                "target_chembl_id": "target_id",
            }
        )
    )

    drugs.to_csv(PROCESSED_DIR / "drugs.csv", index=False)
    targets.to_csv(PROCESSED_DIR / "targets.csv", index=False)
    drug_target_edges.to_csv(PROCESSED_DIR / "drug_target_edges.csv", index=False)

    print(f"Drugs: {len(drugs)}")
    print(f"Targets: {len(targets)}")
    print(f"Drug-target relationships: {len(drug_target_edges)}")


if __name__ == "__main__":
    build_graph_tables()
