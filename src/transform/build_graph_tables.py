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
    for column in df.select_dtypes(include=["object", "string"]).columns:
        df[column] = df[column].fillna("").astype(str).str.strip()
    return df


def validate_columns(df: pd.DataFrame) -> None:
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def build_graph_tables() -> None:
    input_path = RAW_DIR / "chembl_mechanisms_enriched.csv"
    target_gene_metadata = pd.read_csv(RAW_DIR / "chembl_target_gene_metadata.csv")
    target_gene_metadata = clean_text_columns(target_gene_metadata)
    disease_gene = pd.read_csv(RAW_DIR / "open_targets_breast_cancer_associations.csv")
    disease_gene = clean_text_columns(disease_gene)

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
    df[["molecule_chembl_id", "molecule_name", "max_phase"]]
    .drop_duplicates()
    .rename(
        columns={
            "molecule_chembl_id": "drug_id",
            "molecule_name": "drug_name",
        }
        )
    )


    targets = (
    df[["target_chembl_id", "target_name"]]
    .drop_duplicates()
    .rename(
        columns={
            "target_chembl_id": "target_id",
            "target_name": "target_name",
        }
        )       
    )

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
    
    genes = (
    target_gene_metadata[
        (target_gene_metadata["gene_symbol"] != "")
        & (target_gene_metadata["uniprot_id"] != "")
    ][["gene_symbol", "uniprot_id", "organism"]]
    .drop_duplicates()
    )
    
    target_gene_edges = (
    target_gene_metadata[
        (target_gene_metadata["target_id"] != "")
        & (target_gene_metadata["uniprot_id"] != "")
    ][["target_id", "uniprot_id"]]
    .drop_duplicates()
    )
    
    diseases = (
    disease_gene[["disease_id", "disease_name"]]
    .drop_duplicates()
    )
    
    disease_gene_edges = (
    disease_gene[
        ["disease_id", "gene_symbol", "ensembl_gene_id", "association_score"]
    ]
    .drop_duplicates()
    )

    drugs.to_csv(PROCESSED_DIR / "drugs.csv", index=False)
    targets.to_csv(PROCESSED_DIR / "targets.csv", index=False)
    drug_target_edges.to_csv(PROCESSED_DIR / "drug_target_edges.csv", index=False)
    genes.to_csv(PROCESSED_DIR / "genes.csv", index=False)
    target_gene_edges.to_csv(PROCESSED_DIR / "target_gene_edges.csv", index=False)
    diseases.to_csv(PROCESSED_DIR / "diseases.csv", index=False)
    disease_gene_edges.to_csv(PROCESSED_DIR / "disease_gene_edges.csv", index=False)
    

    print(f"Drugs: {len(drugs)}")
    print(f"Targets: {len(targets)}")
    print(f"Drug-target relationships: {len(drug_target_edges)}")
    print(f"Genes: {len(genes)}")
    print(f"Target-gene relationships: {len(target_gene_edges)}")
    print(f"Diseases: {len(diseases)}")
    print(f"Disease-gene relationships: {len(disease_gene_edges)}")


if __name__ == "__main__":
    build_graph_tables()
