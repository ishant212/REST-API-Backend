import logging
import json


class JsonFormatter(logging.Formatter):

    def format(self, record):

        log_record = {
            "level": record.levelname,
            "message": record.getMessage()
        }

        return json.dumps(log_record)


logger = logging.getLogger("closira_logger")

logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()

console_handler.setFormatter(JsonFormatter())

logger.addHandler(console_handler)