import logging
import os
from pathlib import Path
from src.config import settings

config = settings.get_all()


class CustomLogRecord(logging.LogRecord):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pathname = Path(__file__).parent.parent.parent


def setup_logger(log_filename="app.log", log_dir="logs"):
    # Ensure the logging directory exists
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    is_production = os.getenv('ENV') == 'production'
    
    if is_production:
        # Set to CRITICAL level to disable most logging
        log_level = logging.CRITICAL
        handlers = []  # No handlers in production
    else:
        # Ensure the logging directory exists
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        log_filepath = os.path.join(log_dir, log_filename)
        log_level = logging.DEBUG
        handlers = [
            logging.StreamHandler(),
            logging.FileHandler(log_filepath)
        ]

    logging.setLogRecordFactory(CustomLogRecord)
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s [%(levelname)s] [%(module)s] [%(pathname)s]: %(message)s",
        handlers=handlers
    )

    return logging.getLogger()

logger = setup_logger()