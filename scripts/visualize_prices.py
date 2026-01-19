import pandas as pd
import matplotlib.pyplot as plt
import os

# Define paths
input_file = '/opt/airflow/data/processed/energy_prices_cleaned.parquet'
output_dir = '/opt/airflow/data/plots'
output_file = os.path.join(output_dir, 'price_chart.png')

# Ensure directory exists
os.makedirs(output_dir, exist_ok=True)

def generate_plot():
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    # Load data
    df = pd.read_parquet(input_file)
    
    # Create the plot
    plt.figure(figsize=(12, 6))
    plt.plot(df['readingDate'], df['price_with_vat'], marker='o', linestyle='-', color='b')
    
    plt.title('Energy Prices Trend (Including 21% VAT)')
    plt.xlabel('Date/Time')
    plt.ylabel('Price (€)')
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save it
    plt.savefig(output_file)
    print(f"Chart successfully saved to {output_file}")

if __name__ == "__main__":
    generate_plot()