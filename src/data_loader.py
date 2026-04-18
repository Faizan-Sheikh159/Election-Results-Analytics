import pandas as pd


def load_poll_data(file_path: str) -> pd.DataFrame:
    """
    Load poll dataset from CSV.
    """
    df = pd.read_csv(file_path)
    return df