import plotly.express as px
import pandas as pd


def seats_by_party_chart(df: pd.DataFrame):
    winners = df[df["winner"] == 1]
    seats = winners["party"].value_counts().reset_index()
    seats.columns = ["party", "seats_won"]
    seats = seats.head(10)

    fig = px.bar(
        seats,
        x="party",
        y="seats_won",
        title="Top 10 Parties by Seats Won",
        text="seats_won"
    )
    fig.update_layout(xaxis_title="Party", yaxis_title="Seats Won")
    return fig


def total_votes_by_party_chart(df: pd.DataFrame):
    votes = df.groupby("party", as_index=False)["total_votes"].sum()
    votes = votes.sort_values("total_votes", ascending=False).head(10)

    fig = px.bar(
        votes,
        x="party",
        y="total_votes",
        title="Top 10 Parties by Total Votes",
        text="total_votes"
    )
    fig.update_layout(xaxis_title="Party", yaxis_title="Total Votes")
    return fig


def gender_distribution_chart(df: pd.DataFrame):
    gender_df = df["gender"].value_counts().reset_index()
    gender_df.columns = ["gender", "count"]

    fig = px.pie(
        gender_df,
        names="gender",
        values="count",
        title="Candidate Gender Distribution"
    )
    return fig


def education_of_winners_chart(df: pd.DataFrame):
    winners = df[df["winner"] == 1]
    edu = winners["education"].value_counts().reset_index().head(10)
    edu.columns = ["education", "count"]

    fig = px.bar(
        edu,
        x="education",
        y="count",
        title="Top Education Categories Among Winners",
        text="count"
    )
    fig.update_layout(xaxis_title="Education", yaxis_title="Winner Count")
    return fig


def criminal_vs_winning_chart(df: pd.DataFrame):
    ct = pd.crosstab(df["has_criminal_case"], df["is_winner"]).reset_index()
    melted = ct.melt(id_vars="has_criminal_case", var_name="status", value_name="count")

    fig = px.bar(
        melted,
        x="has_criminal_case",
        y="count",
        color="status",
        barmode="group",
        title="Criminal Cases vs Winning Status",
        text="count"
    )
    fig.update_layout(xaxis_title="Has Criminal Case", yaxis_title="Count")
    return fig