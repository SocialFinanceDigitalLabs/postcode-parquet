import pandas as pd
from pathlib import Path

def main():

    # Load input files
    csv_dir = Path("inputs/postcodes")
    files = list(csv_dir.glob("*.csv"))

    # Concatenate and make data easy to process
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    df = df[["pcds", "lad25cd"]]
    df["lad25cd"] = df["lad25cd"].astype("category")

    # Join ctyua25cd
    ctyua25cd_dir = Path("inputs/ctyua25cd/lad25cd_to_ctyua25cd.csv")
    ctyua25cd = pd.read_csv(ctyua25cd_dir, encoding="cp1252")
    ctyua25cd = ctyua25cd[["LAD25CD", "CTYUA25CD"]]
    df = df.merge(ctyua25cd, how="left", left_on="lad25cd", right_on="LAD25CD")

    # Output as parquet
    output_path = Path("output/postcode_la_lookup.parquet")
    df.to_parquet(output_path, index=False)

    print(f"Combined {len(files)} files into {output_path}")

if __name__ == "__main__":
    main()