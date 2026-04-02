import logging
import time
import os
from datetime import datetime

os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename='logs/app.log',
    filemode='w',
    level=logging.INFO,
    format='%(levelname)s - %(message)s'
)


def simulated_work_process():
    duration_seconds = 60
    interval_seconds = 5

    start_time = time.time()
    elapsed_time = 0

    line_count = 0

    while elapsed_time < duration_seconds:
        line_count += 1
        time.sleep(interval_seconds)

        elapsed_time = int(time.time() - start_time)

        current_system_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        logging.info(f"{line_count}. Running for {elapsed_time} seconds. Current time: {current_system_time}")

    logging.error("Task completed")


if __name__ == "__main__":
    simulated_work_process()