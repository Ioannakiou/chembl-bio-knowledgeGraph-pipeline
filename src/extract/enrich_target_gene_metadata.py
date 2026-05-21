from pathlib import Path
import time
import requests
import pandas as pd
from src.config import settings

RAW_DIR = Path("data/raw")


def fetch_target_metadata(target_id: str) -> dict:
    url = f"{settings.chembl_base_url}/target/{target_id}.json"

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        data = response.json()

        components = data.get("target_components", [])

        if not components:
            return {
                "target_id": target_id,
                "uniprot_id": "",
                "gene_symbol": "",
                "organism": data.get("organism", ""),
            }

        component = components[0]

        accession = component.get("accession", "")
        organism = data.get("organism", "")

        gene_symbol = ""
        for synonym in component.get("component_synonyms", []):
            if synonym.get("syn_type") == "GENE_SYMBOL":
                gene_symbol = synonym.get("component_synonym", "")
                break

        return {
            "target_id": target_id,
            "uniprot_id": accession,
            "gene_symbol": gene_symbol,
            "organism": organism,
        }

    except Exception as error:
        print(f"Failed for {target_id}: {error}")
        return {
            "target_id": target_id,
            "uniprot_id": "",
            "gene_symbol": "",
            "organism": "",
        }


def main() -> None:
    input_path = RAW_DIR / "chembl_mechanisms_enriched.csv"

    df = pd.read_csv(input_path)
    target_ids = sorted(df["target_chembl_id"].dropna().unique())

    records = []

    for index, target_id in enumerate(target_ids, start=1):
        records.append(fetch_target_metadata(target_id))

        if index % 25 == 0:
            print(f"Processed {index}/{len(target_ids)} targets")

        time.sleep(0.1)

    output_path = RAW_DIR / "chembl_target_gene_metadata.csv"
    pd.DataFrame(records).to_csv(output_path, index=False)

    print(f"Saved target-gene metadata to {output_path}")


if __name__ == "__main__":
    main()
