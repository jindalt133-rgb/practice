import logging

class WarningAndAboveFilter(logging.Filter):
    def filter(self, record):
        return record.levelno >= logging.WARNING # if true : logs allowed else log blocked

logger = logging.getLogger("demo")
handler = logging.StreamHandler()
handler.addFilter(WarningAndAboveFilter())

logger.addHandler(handler)
logger.setLevel(logging.DEBUG)

logger.debug("This won't show")
logger.info("This won't show")
logger.warning("This will show")
logger.error("This will show")
