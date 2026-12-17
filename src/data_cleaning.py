import pandas as pd


def load_data():

    df = pd.read_excel("data/Superstore.xlsx")

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    df = df.drop_duplicates()

    return df