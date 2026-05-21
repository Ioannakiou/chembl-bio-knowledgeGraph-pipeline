from pathlib import Path
import requests
import pandas as pd
from src.config import settings

RAW_DIR = Path("data/raw")


QUERY = """
query diseaseAssociations($efoId: String!) {
  disease(efoId: $efoId) {
    id
    name
    associatedTargets(page: {index: 0, size: 200}) {
      rows {
        score
        target {
          id
          approvedSymbol
        }
      }
    }
  }
}
"""


def fetch_disease_associations(efo_id: str) -> pd.DataFrame:
    response = requests.post(
        settings.open_targets_graphql_url,
        json={"query": QUERY, "variables": {"efoId": efo_id}},
        timeout=30,
    )
    response.raise_for_status()

    payload = response.json()

    disease = payload["data"]["disease"]
    rows = disease["associatedTargets"]["rows"]

    records = []

    for row in rows:
        records.append(
            {
                "disease_id": disease["id"],
                "disease_name": disease["name"],
                "gene_symbol": row["target"]["approvedSymbol"],
                "ensembl_gene_id": row["target"]["id"],
                "association_score": row["score"],
            }
        )

    return pd.DataFrame(records)


def main() -> None:
    # EFO_0000305 = breast carcinoma / breast cancer-related disease entry
    efo_id = "EFO_0000305"

    df = fetch_disease_associations(efo_id)
    output_path = RAW_DIR / "open_targets_breast_cancer_associations.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} disease-gene associations to {output_path}")


if __name__ == "__main__":
    main()
