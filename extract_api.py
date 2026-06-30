import requests
import duckdb
import pandas as pd

def fetch_and_stage_api_data():
    print("📡 Initializing network handshake with remote Cloud API...")
    url = "https://jsonplaceholder.typicode.com/users"
    
    try:
        # Execute HTTP GET request to pull down raw JSON data streams
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Raise exception for network errors (404, 500, etc.)
        print("📥 Raw API payload successfully retrieved!")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Network Ingestion Failed: {e}")
        return

    # Unpack json payload array to a Python dictionary format
    raw_json_data = response.json()
    
    # Process and convert JSON payload into a clean pandas structural dataframe
    df_users = pd.DataFrame(raw_json_data)
    
    # Deep extraction: Extract nested dictionary fields out of the 'company' object columns
    df_users['company_name'] = df_users['company'].apply(lambda x: x.get('name', 'N/A') if isinstance(x, dict) else 'N/A')
    df_users['company_catchphrase'] = df_users['company'].apply(lambda x: x.get('catchPhrase', 'N/A') if isinstance(x, dict) else 'N/A')
    
    # Strip away the messy non-relational nested dictionaries before database landing
    df_cleaned = df_users.drop(columns=['address', 'company'])
    
    print("💾 Staging extracted pipeline rows into local DuckDB storage...")
    # Connect and stage the raw data inside our cloud database file
    db_conn = duckdb.connect("cloud_analytics.db")
    db_conn.execute("CREATE OR REPLACE TABLE stg_api_users AS SELECT * FROM df_cleaned")
    
    # Verification check
    row_count = db_conn.execute("SELECT COUNT(*) FROM stg_api_users").fetchone()[0]
    print(f"✅ Data landing complete! Staged {row_count} customer accounts into 'stg_api_users'.")
    db_conn.close()

if __name__ == "__main__":
    fetch_and_stage_api_data()