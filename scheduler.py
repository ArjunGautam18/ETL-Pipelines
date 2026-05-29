import schedule
import time
from etl import run_etl  

def start_scheduler():
    print("Scheduler started...")

    schedule.every().day.at("06:00").do(run_etl)

  
    #  TESTING (Every 10 seconds)
    # schedule.every(10).seconds.do(run_etl)

  
    # Run once immediately
   
    run_etl()

  

    while True:
        schedule.run_pending()
        time.sleep(60)  


if __name__ == "__main__":
    start_scheduler()