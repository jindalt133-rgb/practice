# import logging

# logger = logging.getLogger("myApp")
# logger.setLevel(logging.DEBUG)

# # handlers
# fh = logging.FileHandler("app.log")
# ch = logging.StreamHandler()

# # formatter
# fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
# fh.setFormatter(fmt)
# ch.setFormatter(fmt)

# # add handlers
# logger.addHandler(fh)
# logger.addHandler(ch)

# logger.info("Application started")





import logging

handler = logging.FileHandler("app.log")
logger = logging.getLogger("demo")
logger.addHandler(handler)

logger.error("This will go inside app.log")

