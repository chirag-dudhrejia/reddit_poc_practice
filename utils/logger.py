import logging
import json
import sys

logger = logging.getLogger("reddit_ingest")
if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter('%(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.INFO)

def log_structured(level, message, **kwargs):
    payload = {"message": message}
    payload.update(kwargs)
    text = json.dumps(payload, default=str)
    if level == "info":
        logger.info(text)
    elif level == "warning":
        logger.warning(text)
    else:
        logger.error(text)