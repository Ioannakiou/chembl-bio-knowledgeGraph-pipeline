import pandas as pd
import requests
import time
from pathlib import Path
from src.config import settings

RAW_DIR = Path("data/raw")


def fetch_molecule_name(molecule_id):
    url = f"{settings.chembl_base_url}/molecule/{molecule_id}.json"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        return data.get("pref_name", molecule_id)

    except Exception:
        return molecule_id


def fetch_target_name(target_id):
    url = f"{settings.chembl_base_url}/target/{target_id}.json"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        return data.get("pref_name", target_id)

    except Exception:
        return target_id


def main():
    df = pd.read_csv("data/raw/chembl_mechanisms_raw.csv")

    unique_drugs = df["molecule_chembl_id"].dropna().unique()
    unique_targets = df["target_chembl_id"].dropna().unique()

    print(f"Fetching metadata for {len(unique_drugs)} drugs...")
    drug_map = {}

    for i, drug_id in enumerate(unique_drugs):
        drug_map[drug_id] = fetch_molecule_name(drug_id)

        if i % 50 == 0:
            print(f"Processed {i}/{len(unique_drugs)} drugs")

        time.sleep(0.1)

    print(f"Fetching metadata for {len(unique_targets)} targets...")
    target_map = {}

    for i, target_id in enumerate(unique_targets):
        target_map[target_id] = fetch_target_name(target_id)

        if i % 50 == 0:
            print(f"Processed {i}/{len(unique_targets)} targets")

        time.sleep(0.1)

    df["molecule_name"] = df["molecule_chembl_id"].map(drug_map)
    df["target_name"] = df["target_chembl_id"].map(target_map)

    output_path = RAW_DIR / "chembl_mechanisms_enriched.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved enriched file to {output_path}")


if __name__ == "__main__":
    main()
