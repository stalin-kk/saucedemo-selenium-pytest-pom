import logging
import os

def get_logger(name="automaton"):
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger(name)
    if not logger.hasHandlers:
        logger.setLevel(logging.INFO)
        file_handler = logging.FileHandler("logs/test_execution.log")
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    return logger
