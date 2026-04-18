import os
import pandas as pd


def load_clean_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def seats_by_party(df: pd.DataFrame) -> pd.DataFrame:
    winners = df[df["winner"] == 1]
    result = winners["party"].value_counts().reset_index()
    result.columns = ["party", "seats_won"]
    return result


def votes_by_party(df: pd.DataFrame) -> pd.DataFrame:
    result = df.groupby("party", as_index=False)["total_votes"].sum()
    result = result.sort_values(by="total_votes", ascending=False)
    return result


def gender_distribution(df: pd.DataFrame) -> pd.DataFrame:
    result = df["gender"].value_counts().reset_index()
    result.columns = ["gender", "count"]
    return result


def winners_by_education(df: pd.DataFrame) -> pd.DataFrame:
    winners = df[df["winner"] == 1]
    result = winners["education"].value_counts().reset_index()
    result.columns = ["education", "winner_count"]
    return result


def criminal_cases_vs_winning(df: pd.DataFrame) -> pd.DataFrame:
    result = pd.crosstab(df["has_criminal_case"], df["is_winner"]).reset_index()
    return result


def statewise_winning_party(df: pd.DataFrame) -> pd.DataFrame:
    winners = df[df["winner"] == 1]
    grouped = winners.groupby(["state", "party"]).size().reset_index(name="seats")
    grouped = grouped.sort_values(["state", "seats"], ascending=[True, False])
    top_party_per_state = grouped.groupby("state").head(1).reset_index(drop=True)
    return top_party_per_state


def top_10_candidates_by_votes(df: pd.DataFrame) -> pd.DataFrame:
    result = df[["name", "party", "state", "constituency", "total_votes"]].sort_values(
        by="total_votes", ascending=False
    ).head(10)
    return result


def save_tables(df: pd.DataFrame) -> None:
    os.makedirs(os.path.join("outputs", "summary_tables"), exist_ok=True)

    seats_by_party(df).to_csv(os.path.join("outputs", "summary_tables", "seats_by_party.csv"), index=False)
    votes_by_party(df).to_csv(os.path.join("outputs", "summary_tables", "votes_by_party.csv"), index=False)
    gender_distribution(df).to_csv(os.path.join("outputs", "summary_tables", "gender_distribution.csv"), index=False)
    winners_by_education(df).to_csv(os.path.join("outputs", "summary_tables", "winners_by_education.csv"), index=False)
    criminal_cases_vs_winning(df).to_csv(os.path.join("outputs", "summary_tables", "criminal_cases_vs_winning.csv"), index=False)
    statewise_winning_party(df).to_csv(os.path.join("outputs", "summary_tables", "statewise_winning_party.csv"), index=False)
    top_10_candidates_by_votes(df).to_csv(os.path.join("outputs", "summary_tables", "top_10_candidates_by_votes.csv"), index=False)