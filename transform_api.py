import duckdb

def transform_staged_api_data():
    print("🧠 Spinning up SQL Transformation Engine inside DuckDB...")
    
    # Connect to our cloud analytics storage layer
    db_conn = duckdb.connect("cloud_analytics.db")
    
    print("⚡ Parsing raw API attributes into structured corporate analytics marts...")
    
    # Advanced SQL modeling: extracting email domains to classify account targets
    db_conn.execute("""
        CREATE OR REPLACE TABLE fct_corporate_user_marts AS 
        SELECT 
            id AS user_id,
            name AS full_name,
            username AS profile_handle,
            email,
            -- Split email string to pull out the raw domain company name
            string_split(email, '@')[2] AS email_domain,
            phone AS contact_number,
            website,
            company_name,
            company_catchphrase,
            
            -- Logical business indicator flag: checking for high-tier corporate targets
            CASE 
                WHEN website LIKE '%.com' OR website LIKE '%.org' THEN 'Enterprise Target'
                ELSE 'Standard Account'
            END AS account_tier_classification
            
        FROM stg_api_users;
    """)
    
    # Verify our warehouse modeling script
    check_df = db_conn.execute("""
        SELECT 
            user_id, 
            full_name, 
            email_domain, 
            account_tier_classification 
        FROM fct_corporate_user_marts 
        LIMIT 5
    """).df()
    
    print("\n✅ Analytical Warehouse Transformation Complete! Previewing Corporate Mart Rows:")
    print(check_df)
    
    db_conn.close()

if __name__ == "__main__":
    transform_staged_api_data()