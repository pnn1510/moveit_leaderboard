from loguru import logger
import sys
import json


def custom_json_sink(message):
    record = message.record

    payload = {
        "timestamp": record["time"].isoformat(),
        "level": record["level"].name,
        "function": record["function"],
        "message": record["message"],
    }
    print(json.dumps(payload), file=sys.stdout)


def setup_logger():
    logger.remove()
    logger.add(custom_json_sink)


def get_logger(logger_name: str):
    logger.bind(name=logger_name)
    return logger
