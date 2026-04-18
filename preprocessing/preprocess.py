import pandas as pd


def clean_column_name(col: str) -> str:
    col = col.strip().lower()
    col = col.replace("\n", "_")
    col = col.replace(" ", "_")
    col = col.replace("__", "_")
    return col


def preprocess_data(input_path: str, output_path: str) -> pd.DataFrame:
    df = pd.read_csv(input_path)

    df.columns = [clean_column_name(col) for col in df.columns]

    df["criminal_cases"] = pd.to_numeric(df["criminal_cases"], errors="coerce")
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["winner"] = pd.to_numeric(df["winner"], errors="coerce")
    df["total_votes"] = pd.to_numeric(df["total_votes"], errors="coerce")
    df["total_electors"] = pd.to_numeric(df["total_electors"], errors="coerce")
    df["over_total_votes_polled_in_constituency"] = pd.to_numeric(
        df["over_total_votes_polled_in_constituency"], errors="coerce"
    )
    df["over_total_electors_in_constituency"] = pd.to_numeric(
        df["over_total_electors_in_constituency"], errors="coerce"
    )

    df["gender"] = df["gender"].fillna("Unknown")
    df["education"] = df["education"].fillna("Unknown")
    df["category"] = df["category"].fillna("Unknown")
    df["party"] = df["party"].fillna("Unknown")
    df["state"] = df["state"].fillna("Unknown")
    df["constituency"] = df["constituency"].fillna("Unknown")

    df["is_winner"] = df["winner"].apply(lambda x: "Winner" if x == 1 else "Not Winner")
    df["has_criminal_case"] = df["criminal_cases"].apply(
        lambda x: "Yes" if pd.notna(x) and x > 0 else "No"
    )

    df = df.drop_duplicates()
    df.to_csv(output_path, index=False)

    return df