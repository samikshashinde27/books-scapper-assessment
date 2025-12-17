BOT_NAME = "bookscraper"

SPIDER_MODULES = ["bookscraper.spiders"]
NEWSPIDER_MODULE = "bookscraper.spiders"

ADDONS = {}

# Obey robots.txt rules
ROBOTSTXT_OBEY = True

# Concurrency and throttling settings
#CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"

ITEM_PIPELINES = {
    'bookscraper.pipelines.MongoDBPipeline': 300,
}

MONGO_URI = "mongodb://localhost:27017"
MONGO_DATABASE = "booksdb"
MONGO_COLLECTION = "books"


LOG_ENABLED = True
LOG_LEVEL = "INFO"
LOG_DIR = "logs"
LOG_FILE = "logs/scraper.log" 


EXTENSIONS = {
    'bookscraper.extensions.SpiderSummaryLogger': 500,
}
DUPEFILTER_DEBUG = True
