import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    print(f"Loaded {path} | Shape: {df.shape}")
    return df

def clean_data(df):
    df = df.drop_duplicates()
    for col in df.select_dtypes(include='number').columns:
        df[col] = df[col].fillna(df[col].median())
    return df

if __name__ == "__main__":
    print("=== OmniRetail AI - Data Pipeline ===")
    df = load_data("cleaned_indian_data.csv")
    df = clean_data(df)
    df.to_csv("data/processed/cleaned_output.csv", index=False)
    print("Saved to data/processed/cleaned_output.csv")
    print("Pipeline ready!")