import pandas as pd
import matplotlib.pyplot as plt

def load_data(filepath):
    df = pd.read_csv(filepath)
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def calculate_summary(df: pd.DataFrame):
    categories = df.groupby('Category')['Amount'].sum()
    return categories




if __name__ == "__main__":
    file_path = "data/transactions.csv"
    df = load_data(file_path)

    print("--twoje transakcje--")
    print(df.head())

    categories = calculate_summary(df)
    print("\n--- Podsumowanie wydatków ---")
    print(categories)

    plt.pie(x = categories, labels=categories.index,autopct="%1.1f%%")
    plt.title("Wizualizacja kategorii wydatków",)
    plt.show()