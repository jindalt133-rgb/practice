import logging

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("Debug message")
logging.info("Starting the application")
logging.warning("Low disk space warning")
logging.error("File not found error")
logging.critical("Critical failure in system")
