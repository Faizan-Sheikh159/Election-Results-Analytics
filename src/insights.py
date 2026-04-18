import os
import pandas as pd


def generate_insights(df: pd.DataFrame) -> str:
    winners = df[df["winner"] == 1]
    top_party = winners["party"].value_counts().idxmax()
    top_party_seats = winners["party"].value_counts().max()

    top_vote_candidate = df.loc[df["total_votes"].idxmax()]
    total_candidates = df.shape[0]
    total_winners = winners.shape[0]

    gender_counts = df["gender"].value_counts()
    male_count = gender_counts.get("MALE", 0)
    female_count = gender_counts.get("FEMALE", 0)

    lines = []
    lines.append("Election Results Analytics Summary")
    lines.append("=" * 40)
    lines.append(f"Total candidates analyzed: {total_candidates}")
    lines.append(f"Total winners: {total_winners}")
    lines.append(f"Top party by seats: {top_party} ({top_party_seats} seats)")
    lines.append(
        f"Candidate with highest total votes: {top_vote_candidate['name']} "
        f"({top_vote_candidate['party']}) - {int(top_vote_candidate['total_votes'])} votes"
    )
    lines.append(f"Male candidates: {male_count}")
    lines.append(f"Female candidates: {female_count}")

    return "\n".join(lines)


def save_insights_report(df: pd.DataFrame) -> None:
    os.makedirs(os.path.join("outputs", "reports"), exist_ok=True)
    report = generate_insights(df)

    with open(os.path.join("outputs", "reports", "insights_report.txt"), "w", encoding="utf-8") as f:
        f.write(report)