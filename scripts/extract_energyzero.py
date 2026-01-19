import requests
import json
import os
from datetime import datetime, timedelta

def fetch_energy_data():
    # 1. Calculate the dates (Today and 7 days ago)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    # Format dates to work with the API (YYYY-MM-DD)
    start_str = start_date.strftime('%Y-%m-%d')
    end_str = end_date.strftime('%Y-%m-%d')

    print(f"Fetching data from {start_str} to {end_str}...")

    # 2. The API URL (The address where the data lives)
    url = f"https://api.energyzero.nl/v1/energyprices?fromDate={start_str}T00:00:00.000Z&tillDate={end_str}T23:59:59.999Z&interval=4&usageType=1&inclBtw=false"

    # 3. Make the request (Go get the data!)
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        # 4. Create a unique filename using today's date/time
        timestamp = end_date.strftime('%Y%m%d_%H%M%S')
        file_path = f"/opt/airflow/data/raw/energy_{timestamp}.json"

        # 5. Save the data to a JSON file
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)
        
        print(f"✅ Success! Data saved to: {file_path}")
    else:
        print(f"❌ Failed to get data. Error code: {response.status_code}")

if __name__ == "__main__":
    fetch_energy_data()