from etl import run_etl
from scheduler import start_scheduler
from logging_config import setup_logger
from logging import getLogger
from report import generate_reports
import graph 

# Setup logging
setup_logger()
logger = getLogger()


def main():
    print("Select mode:")
    print("1. Run ETL once")
    print("2. Start Scheduler")
    print("3. Generate Reports")
    print("4. Generate Charts")   # ← Add this option

    choice = input("Enter choice (1/2/3/4): ")

    if choice == "1":
        logger.info("Running ETL once")
        run_etl()
        print("ETL completed successfully!")

    elif choice == "2":
        logger.info("Starting scheduler")
        start_scheduler()

    elif choice == "3":
        logger.info("Generating reports")
        generate_reports()

    elif choice == "4":                          
        logger.info("Generating charts")
        graph.chart_avg_balance()
        graph.chart_credit_category()
        graph.chart_top_customers()
        graph.chart_credit_score()
        graph.chart_balance_category()
        graph.chart_gender()
        graph.chart_kyc()
        graph.chart_branch()
        graph.chart_age_vs_balance()
        print("All charts generated in 'charts/' folder")

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()