import os
import logging
from datetime import datetime


def get_logger(name: str, file_name: str = "log", level: str = "INFO") -> logging.Logger:
    """
    Creates and configures a logger.

    Args:
        name (str): Name of the logger (usually __name__).
        file_name (str, optional): Log file name. Defaults to timestamped file.
        level (str): Logging level ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL").

    Returns:
        logging.Logger: Configured logger instance.
    """
    logs_path = "logs"
    os.makedirs(logs_path, exist_ok=True)

    if file_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"{name}_{timestamp}.log"

    log_file_path = os.path.join(logs_path, file_name)

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Prevent adding multiple handlers if logger is reused
    if not logger.handlers:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(
            logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        )

        file_handler = logging.FileHandler(log_file_path, mode="a")
        file_handler.setFormatter(
            logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        )

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

        logger.info(f"===== New Logging Session Started: {name} =====")

    return logger
