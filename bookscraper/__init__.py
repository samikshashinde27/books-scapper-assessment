import os
from scrapy.utils.log import configure_logging

LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")

# Create logs directory before Scrapy initializes its loggers
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# Enable default logging (Scrapy writes in real-time)
configure_logging()
