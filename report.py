import pandas as pd
import sqlite3
from logging_config import setup_logger
from logging import getLogger

# Setup logging
setup_logger()
logger = getLogger()


def generate_reports():
    logger.info("Report generation started")

    # Connect to database
    conn = sqlite3.connect("bank.db")

    # ---------------------------
    # Report 1: Average Balance by Account Type
    # ---------------------------
    query1 = """
        SELECT Account_Type,
               ROUND(AVG(Account_Balance_NPR), 2) AS Avg_Balance_NPR,
               ROUND(AVG(Balance_USD), 2) AS Avg_Balance_USD
        FROM Bank_Customers
        GROUP BY Account_Type
    """
    report1 = pd.read_sql(query1, conn)
    report1.to_csv("report_avg_balance.csv", index=False)
    logger.info("Report 1 generated")

    # ---------------------------
    # Report 2: Customers by Credit Category
    # ---------------------------
    query2 = """
        SELECT Credit_Category, COUNT(*) AS Total_Customers
        FROM Bank_Customers
        GROUP BY Credit_Category
        ORDER BY Total_Customers DESC
    """
    report2 = pd.read_sql(query2, conn)
    report2.to_csv("report_credit_category.csv", index=False)
    logger.info("Report 2 generated")

    # ---------------------------
    # Report 3: Top 5 Customers
    # ---------------------------
    query3 = """
        SELECT Customer_ID, Full_Name, Account_Balance_NPR, Balance_USD
        FROM Bank_Customers
        ORDER BY Account_Balance_NPR DESC
        LIMIT 5
    """
    report3 = pd.read_sql(query3, conn)
    report3.to_csv("report_top_customers.csv", index=False)
    logger.info("Report 3 generated")

    conn.close()
    logger.info("Report generation completed")


if __name__ == "__main__":
    generate_reports()