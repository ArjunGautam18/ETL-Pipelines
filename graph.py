import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os


CLEAN_CSV   = "clean_bank.csv"
RPT_BALANCE = "report_avg_balance.csv"
RPT_CREDIT  = "report_credit_category.csv"
RPT_TOP     = "report_top_customers.csv"

OUTPUT_DIR = "charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------
# LOAD DATA
# ---------------------------
df         = pd.read_csv(CLEAN_CSV)
df_balance = pd.read_csv(RPT_BALANCE)
df_credit  = pd.read_csv(RPT_CREDIT)
df_top     = pd.read_csv(RPT_TOP)

# ---------------------------
# COMMON SAVE FUNCTION
# ---------------------------
def save_chart(filename):
    plt.savefig(os.path.join(OUTPUT_DIR, filename))
    plt.close()

# ---------------------------
# CHART FUNCTIONS
# ---------------------------
def chart_avg_balance():
    plt.bar(df_balance["Account_Type"], df_balance["Avg_Balance_NPR"])
    plt.title("Average Balance by Account Type")
    plt.xlabel("Account Type")
    plt.ylabel("Balance (NPR)")
    save_chart("chart1.png")


def chart_credit_category():
    plt.pie(df_credit["Total_Customers"],
            labels=df_credit["Credit_Category"],
            autopct="%1.1f%%")
    plt.title("Credit Category Distribution")
    save_chart("chart2.png")


def chart_top_customers():
    top = df_top.sort_values("Account_Balance_NPR")
    plt.barh(top["Full_Name"], top["Account_Balance_NPR"])
    plt.title("Top Customers by Balance")
    plt.xlabel("Balance (NPR)")
    save_chart("chart3.png")


def chart_credit_score():
    plt.hist(df["Credit_Score"].dropna(), bins=20)
    plt.title("Credit Score Distribution")
    plt.xlabel("Credit Score")
    plt.ylabel("Count")
    save_chart("chart4.png")


def chart_balance_category():
    counts = df["Balance_Category"].value_counts()
    plt.pie(counts, labels=counts.index, autopct="%1.1f%%")
    plt.title("Balance Category")
    save_chart("chart5.png")


def chart_gender():
    counts = df["Gender"].value_counts()
    plt.bar(counts.index, counts.values)
    plt.title("Gender Distribution")
    save_chart("chart6.png")


def chart_kyc():
    counts = df["KYC_Status"].value_counts()
    plt.barh(counts.index, counts.values)
    plt.title("KYC Status")
    save_chart("chart7.png")


def chart_branch():
    counts = df["Branch"].value_counts().head(8)
    plt.bar(counts.index, counts.values)
    plt.xticks(rotation=30)
    plt.title("Top Branches")
    save_chart("chart8.png")


def chart_age_vs_balance():
    plt.scatter(df["Age"], df["Account_Balance_NPR"])
    plt.title("Age vs Balance")
    plt.xlabel("Age")
    plt.ylabel("Balance (NPR)")
    save_chart("chart9.png")


# ---------------------------
# RUN ALL
# ---------------------------
if __name__ == "__main__":
    chart_avg_balance()
    chart_credit_category()
    chart_top_customers()
    chart_credit_score()
    chart_balance_category()
    chart_gender()
    chart_kyc()
    chart_branch()
    chart_age_vs_balance()

    print("All charts saved in 'charts' folder")