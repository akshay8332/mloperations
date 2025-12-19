import logging, os
from datetime import datetime

LOG_FILE = f"logs/{datetime.now().strftime('%m%d%Y__%H%M%S')}.log"
log_path = os.path.join(os.getcwd() ,LOG_FILE)
os.makedirs(os.path.dirname(log_path), exist_ok=True)


LOG_FILE_PATH = os.path.join(log_path,LOG_FILE)

logging.basicConfig(
    filename=log_path,
    format="[%(asctime)s] %(levelname)s - %(message)s",
    level=logging.INFO,
)

if __name__ == "__main__":
    logging.info("Logging has been set up.")