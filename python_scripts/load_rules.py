from pathlib import Path

import pandas as pd


def get_data_path() -> Path:
    """
    Return the path to the master NCBE TSV file.

    We assume the repo structure:

        visual-mbe-prep/
          data/
            ncbe_rules_master_rule_list.tsv
          scripts/
            load_rules.py  (this file)
    """
    repo_root = Path(__file__).resolve().parents[1]
    data_path = repo_root / "data" / "ncbe_rules_master_rule_list.tsv"
    return data_path


def load_rules() -> pd.DataFrame:
    """
    Load the rules TSV into a pandas DataFrame.

    All columns are loaded as strings so we never lose leading zeros
    or special formatting in IDs.
    """
    data_path = get_data_path()
    df = pd.read_csv(data_path, sep="\t", dtype=str)
    # Make sure we never have NaN; empty cells become empty strings
    df = df.fillna("")
    return df


def save_rules(df: pd.DataFrame, filename: str = "ncbe_rules_master_rule_list_working.tsv") -> Path:
    """
    Save a DataFrame back to the data folder with the given filename.
    Returns the path to the written file.
    """
    repo_root = Path(__file__).resolve().parents[1]
    out_path = repo_root / "data" / filename
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, sep="\t", index=False)
    return out_path


def main() -> None:
    df = load_rules()

    # Basic sanity stats
    total_rows = len(df)
    unique_ids = df["Umbrella ID"].nunique() if "Umbrella ID" in df.columns else "N/A"
    subjects = df["Subject"].value_counts().to_dict() if "Subject" in df.columns else {}

    print("Loaded rules table")
    print(f"  Total rows:         {total_rows}")
    print(f"  Unique Umbrella IDs:{unique_ids}")
    print("  Rows per subject:")
    for subj, count in subjects.items():
        print(f"    {subj}: {count}")

    # Write a working copy we can later enrich without touching the original
    out_path = save_rules(df)
    print(f"\nWorking copy written to: {out_path}")


if __name__ == "__main__":
    main()