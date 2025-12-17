***/-----------Scrapy Project Folder Structure-----------/***

bookscraper/
│
├── bookscraper/
│   ├── spiders/
│   │   └── books.py
│   ├── __init__.py
│   ├── extensions.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   ├── settings.py
│
├── logs/
│
└── scrapy.cfg


***/--------------Project Overview-------------/***

This is a complete Scrapy project created for scraping https://books.toscrape.com/
.
The scraper extracts title, price, and availability of books, handles pagination, supports page limits, uses MongoDB for storage, and saves logs for debugging and monitoring.


***/ spiders/. /***

This is where all spider files are stored.

books.py
The main scraper that:

1. Scrapes all books from the website

2. Extracts title, price, and in-stock status

3. Follows pagination

4. Supports optional page-limit

5. Includes error handling for HTTP errors and HTML structure changes


***/items.py/***

Defines the data structure for scraped items.
Acts like a schema to ensure each scraped record contains the correct fields:

Title

Price

Availability


***/ pipelines.py /***

Handles post-processing of scraped data before saving.

Your pipeline:

1. Connects to MongoDB

2. Inserts scraped records into a collection

3. Prevents duplicate entries using a check or unique index

4. Closes DB connection properly


***/ settings.py /***

Contains all global Scrapy configuration:

1. MongoDB connection settings

2. Enabling pipelines

3. Log file settings

4. Crawler behavior (download delays, concurrency, robot rules)

5. Path to log directory (logs/)

6. Project metadata


***/ logs/ /***

This folder stores:

1. Error logs

2. Crawl summaries

3. Debug information


***/ extensions.py /***

I created a custom Scrapy extension that listens for the spider_closed event and logs a complete crawl summary—total pages, scraped items, duplicates, warnings, and errors—making debugging and monitoring easy.



 **/ note: /**


If you want to save the scraped data into a CSV file, run:

command :   scrapy crawl books -o data.csv

Otherwise, the data will be stored in the MongoDB database (as configured in the pipeline).

command :   scrapy crawl books