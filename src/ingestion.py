import pandas as pd
import os

RAW_PATH = "data/raw/olist"
OUTPUT_PATH = "data/processed"

def load_csv(file_name):
    path = os.path.join(RAW_PATH, file_name)
    df = pd.read_csv(path)
    print(f"Loaded {file_name} shape: {df.shape}")
    return df


def save_parquet(df, name):
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    out_path = os.path.join(OUTPUT_PATH, name)
    df.to_parquet(out_path, index=False)
    print(f"Saved {name}")


def main():
    orders = load_csv("olist_orders_dataset.csv")
    customers = load_csv("olist_customers_dataset.csv")

    print(orders.head())
    print(customers.head())

    save_parquet(orders, "orders.parquet")
    save_parquet(customers, "customers.parquet")


if __name__ == "__main__":
    main()