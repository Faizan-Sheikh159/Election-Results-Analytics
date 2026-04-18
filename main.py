import os
import pandas as pd

from preprocessing.preprocess import preprocess_data
from src.analysis import save_tables
from src.visualization import create_all_visualizations
from src.insights import save_insights_report


def main():
    raw_file = os.path.join("data", "Lok Sabha 2019.csv")
    cleaned_file = os.path.join("data", "cleaned_lok_sabha_2019.csv")

    print("Starting preprocessing...")
    df = preprocess_data(raw_file, cleaned_file)
    print("Preprocessing done.")

    print("Saving summary tables...")
    save_tables(df)
    print("Summary tables saved.")

    print("Generating charts...")
    create_all_visualizations(df)
    print("Charts saved in images/")

    print("Generating insights report...")
    save_insights_report(df)
    print("Insights report saved.")

    print("Project run completed successfully.")


if __name__ == "__main__":
    main()