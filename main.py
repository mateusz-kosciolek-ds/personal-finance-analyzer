import pandas as pd

def load_data(filepath):
    df = pd.read_csv(filepath)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


if __name__ == "__main__":
    file_path = "data/transactions.csv"
    df = load_data(file_path)

    print("--twoje transakcje--")
    print(df.head())

    print("\n--- Podsumowanie wydatków ---")
    print(df.groupby('Category')['Amount'].sum()) # Grupuje wydatki według kategorii
    print("end")