import sqlite3

def storage_choice(df):
    
    # 1. Save to CSV
    df.to_csv("clean_bank.csv", index=False)

    # 2. Save to SQLite database
    conn = sqlite3.connect("bank.db")
    df.to_sql("Bank_Customers", conn, if_exists="replace", index=False)

    return conn