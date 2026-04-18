import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_style("whitegrid")


def plot_seats_by_party(df: pd.DataFrame) -> None:
    winners = df[df["winner"] == 1]
    seat_counts = winners["party"].value_counts().head(10)

    plt.figure(figsize=(12, 6))
    seat_counts.plot(kind="bar")
    plt.title("Top 10 Parties by Seats Won")
    plt.xlabel("Party")
    plt.ylabel("Seats Won")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join("images", "seats_by_party.png"))
    plt.close()


def plot_votes_by_party(df: pd.DataFrame) -> None:
    party_votes = df.groupby("party")["total_votes"].sum().sort_values(ascending=False).head(10)

    plt.figure(figsize=(12, 6))
    party_votes.plot(kind="bar")
    plt.title("Top 10 Parties by Total Votes")
    plt.xlabel("Party")
    plt.ylabel("Total Votes")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join("images", "top_parties_votes.png"))
    plt.close()


def plot_gender_distribution(df: pd.DataFrame) -> None:
    gender_counts = df["gender"].value_counts()

    plt.figure(figsize=(8, 5))
    gender_counts.plot(kind="bar")
    plt.title("Candidate Gender Distribution")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join("images", "gender_distribution.png"))
    plt.close()


def plot_winners_education(df: pd.DataFrame) -> None:
    winners = df[df["winner"] == 1]
    education_counts = winners["education"].value_counts().head(10)

    plt.figure(figsize=(12, 6))
    education_counts.plot(kind="bar")
    plt.title("Top Education Categories Among Winners")
    plt.xlabel("Education")
    plt.ylabel("Winner Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join("images", "winners_education.png"))
    plt.close()


def plot_criminal_cases_vs_winning(df: pd.DataFrame) -> None:
    ctab = pd.crosstab(df["has_criminal_case"], df["is_winner"])

    ctab.plot(kind="bar", figsize=(8, 5))
    plt.title("Criminal Cases vs Winning Status")
    plt.xlabel("Has Criminal Case")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join("images", "criminal_cases_vs_winning.png"))
    plt.close()


def create_all_visualizations(df: pd.DataFrame) -> None:
    os.makedirs("images", exist_ok=True)
    plot_seats_by_party(df)
    plot_votes_by_party(df)
    plot_gender_distribution(df)
    plot_winners_education(df)
    plot_criminal_cases_vs_winning(df)