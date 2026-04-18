import pandas as pd
import streamlit as st


@st.cache_data
def load_data(path="data/cleaned_lok_sabha_2019.csv"):
    return pd.read_csv(path)


def get_winners(df):
    return df[df["winner"] == 1].copy()