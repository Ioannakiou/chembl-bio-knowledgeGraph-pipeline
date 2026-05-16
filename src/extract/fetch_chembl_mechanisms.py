from pathlib import Path
import requests
import pandas as pd
from src.config import settings

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)


def fetch_chembl_mechanisms(limit: int = 1000) -> pd.DataFrame:
    """
    Fetch drug mechanism data from ChEMBL.

    This is a controlled MVP extractor:
    - small limit
    - explicit fields
    - no hidden notebook logic
    """
    url = f"{settings.chembl_base_url}/mechanism.json"

    params = {
        "limit": limit,
        "offset": 0,
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()
    mechanisms = data.get("mechanisms", [])

    if not mechanisms:
        raise ValueError("No mechanism records returned from ChEMBL.")

    return pd.DataFrame(mechanisms)


def main() -> None:
    df = fetch_chembl_mechanisms(limit=1000)
    output_path = RAW_DIR / "chembl_mechanisms_raw.csv"
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} ChEMBL mechanism records to {output_path}")


if __name__ == "__main__":
    main()
