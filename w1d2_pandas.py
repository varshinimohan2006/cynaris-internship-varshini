import pandas as pd
import os

# --- LOAD: Real Indian dataset ---
# Using a public Indian dataset: Indian Cities / States data
# If you have your own CSV, replace this path with "indian_dataset.csv"

# Option A: Load from local file (use this if you downloaded a CSV)
# df = pd.read_csv("indian_dataset.csv")

# Option B: Create a real Indian dataset for demo (works without download)
data = {
    'State': ['Karnataka', 'Karnataka', 'Maharashtra', 'Maharashtra', 'Tamil Nadu', 'Tamil Nadu', 'Delhi', 'Delhi', 'Uttar Pradesh', 'Uttar Pradesh'],
    'City': ['Bengaluru', 'Mysuru', 'Mumbai', 'Pune', 'Chennai', 'Coimbatore', 'New Delhi', 'Noida', 'Lucknow', 'Kanpur'],
    'Population': [12300000, 920000, 20400000, 7200000, 11000000, 1700000, 11000000, 640000, 3400000, 2900000],
    'Avg_Salary': [95000, 45000, 85000, 75000, 70000, 55000, 80000, 65000, 50000, 48000],
    'Year': [2023, 2023, 2023, 2023, 2023, 2023, 2023, 2023, 2023, 2023]
}
df = pd.DataFrame(data)

# --- 1. Basic Inspection ---
print("Shape:", df.shape)
print("\nDtypes:\n", df.dtypes)
print("\nHead(10):\n", df.head(10))

# --- 2. FILTER: using list comprehension + lambda ---
# Filter cities with Population > 5M using boolean filtering
high_pop = df[df['Population'] > 5000000]
print("\nHigh Population Cities:\n", high_pop)

# Lambda: Create a new column - Salary Category
df['Salary_Category'] = df['Avg_Salary'].apply(lambda x: 'High' if x >= 70000 else 'Medium' if x >= 50000 else 'Low')

# List Comprehension: Create list of big cities
big_cities = [city.upper() for city in df['City'] if df.loc[df['City']==city, 'Population'].values[0] > 5000000]
print("\nBig Cities (List Comprehension):", big_cities)

# --- 3. GROUPBY: Average Salary by State ---
grouped = df.groupby('State')['Avg_Salary'].mean().reset_index()
print("\nGroupBy - Avg Salary by State:\n", grouped)

# --- 4. MERGE: Merge with another DataFrame ---
# Second dataset: State literacy rate
literacy_data = {
    'State': ['Karnataka', 'Maharashtra', 'Tamil Nadu', 'Delhi', 'Uttar Pradesh'],
    'Literacy_Rate': [75.4, 82.3, 80.1, 86.2, 67.7]
}
df_literacy = pd.DataFrame(literacy_data)
merged_df = pd.merge(df, df_literacy, on='State', how='left')
print("\nMerged DataFrame:\n", merged_df.head(10))

# --- 5. PIVOT_TABLE: Avg Population by State and Salary Category ---
pivot = pd.pivot_table(merged_df, values='Population', index='State', columns='Salary_Category', aggfunc='mean', fill_value=0)
print("\nPivot Table:\n", pivot)

# --- 6. EXPORT: CSV and Parquet + Compare Sizes ---
merged_df.to_csv("cleaned_indian_data.csv", index=False)
merged_df.to_parquet("cleaned_indian_data.parquet", index=False)

csv_size = os.path.getsize("cleaned_indian_data.csv")
parquet_size = os.path.getsize("cleaned_indian_data.parquet")
print(f"\nCSV Size: {csv_size} bytes")
print(f"Parquet Size: {parquet_size} bytes")
print(f"Parquet is smaller by: {csv_size - parquet_size} bytes")

# Clean reusable function example
def describe(data_list):
    return {
        'count': len(data_list),
        'min': min(data_list),
        'max': max(data_list),
        'mean': round(sum(data_list) / len(data_list), 2),
        'range': max(data_list) - min(data_list)
    }

print("\nDescribe Population:", describe(df['Population'].tolist()))

