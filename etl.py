import pandas as pd
import sqlite3
import numpy as np
from datetime import datetime
import logging

# ---------------------------
# LOGGING SETUP
# ---------------------------
logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --------------------------- 
# EXTRACT
# ---------------------------
def extract(path):
    logging.info("Starting data extraction")

    df = pd.read_csv(path)

    df["Account_Balance_NPR"] = pd.to_numeric(df["Account_Balance_NPR"], errors="coerce")
    df["Credit_Score"] = pd.to_numeric(df["Credit_Score"], errors="coerce")
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    logging.info("Extraction completed")
    return df


# ---------------------------
# TRANSFORM
# ---------------------------
def transform(df):
    logging.info("Starting transformation")

    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Credit_Score"] = df["Credit_Score"].fillna(df["Credit_Score"].median())
    df["Risk_Level"] = df["Risk_Level"].fillna("Unknown")

    df["Age"] = df["Age"].astype(int)
    df["Account_Open_Date"] = pd.to_datetime(df["Account_Open_Date"], errors="coerce")

    text_cols = ["KYC_Status", "Risk_Level", "Account_Type", "Gender", "Occupation", "Branch"]
    for col in text_cols:
        df[col] = df[col].str.strip().str.title()

    # Credit category using elif
    def credit_category(x):
        if x >= 750:
            return "Excellent"
        elif x >= 650:
            return "Good"
        elif x >= 500:
            return "Fair"
        else:
            return "Poor"

    df["Credit_Category"] = df["Credit_Score"].apply(credit_category)

    # Balance category
    def balance_category(x):
        if x >= 1500000:
            return "High"
        elif x >= 700000:
            return "Medium"
        else:
            return "Low"

    df["Balance_Category"] = df["Account_Balance_NPR"].apply(balance_category)

    today = pd.Timestamp(datetime.today().date())
    df["Account_Age_Years"] = ((today - df["Account_Open_Date"]).dt.days / 365).round(1)

    df["Balance_USD"] = (df["Account_Balance_NPR"] * 0.0075).round(2)

    logging.info("Transformation completed")
    return df


# ---------------------------
# LOAD
# ---------------------------
def load(df, csv_path, db_name):
    logging.info("Starting load process")

    df.to_csv(csv_path, index=False)

    conn = sqlite3.connect(db_name)
    df.to_sql("Bank_Customers", conn, if_exists="replace", index=False)
    conn.close()

    logging.info("Data loaded successfully")


# ---------------------------
# RUN ETL FUNCTION
# ---------------------------
def run_etl():
    logging.info("ETL Process Started")

    df = extract("raw_bank.csv")
    df = transform(df)
    load(df, "clean_bank.csv", "bank.db")

    logging.info("ETL Process Completed Successfully")
    print("ETL Process Completed Successfully!")


# ---------------------------
# MAIN
# ---------------------------
if __name__ == "__main__":
    run_etl()