import pandas as pd
import json
import glob
import os

def transform_data():
    # 1. Find the latest JSON file in data/raw/
    list_of_files = glob.glob('/opt/airflow/data/raw/*.json')
    if not list_of_files:
        print("❌ No JSON files found in data/raw/")
        return
    
    latest_file = max(list_of_files, key=os.path.getctime)
    print(f"Reading latest file: {latest_file}")

    # 2. Load the data
    with open(latest_file, 'r') as f:
        raw_json = json.load(f)
    
    # The EnergyZero API puts the actual prices inside a list called 'Prices'
    df = pd.DataFrame(raw_json['Prices'])

    # 3. TRANSFORMATION: Split Date and Time
    # Convert the 'readingDate' string into a real Python Datetime object
    df['readingDate'] = pd.to_datetime(df['readingDate'])
    
    # Create two new columns
    df['Date'] = df['readingDate'].dt.date
    df['Time'] = df['readingDate'].dt.time

    # 4. TRANSFORMATION: Add 21% VAT (Tax)
    # We create a new column 'Price_with_VAT'
    df['Price_with_VAT'] = df['price'] * 1.21

    # 5. CLEANUP: Keep only the columns we want and rename them nicely
    df = df[['Date', 'Time', 'price', 'Price_with_VAT']]
    df.columns = ['Date', 'Time', 'Base_Price', 'Price_with_VAT']

    # 6. LOAD: Save as Parquet
    output_path = "/opt/airflow/data/processed/energy_transformed.parquet"
    df.to_parquet(output_path, index=False)
    
    print(f"✅ Success! Cleaned data saved to: {output_path}")
    print("\n--- Preview of your cleaned data ---")
    print(df.head()) # Shows the first 5 rows

if __name__ == "__main__":
    transform_data()