from scrapy import signals
import logging

class SpiderSummaryLogger:

    @classmethod
    def from_crawler(cls, crawler):
        ext = cls()

        crawler.signals.connect(ext.spider_closed, signal=signals.spider_closed)
        return ext

    def spider_closed(self, spider):
        stats = spider.crawler.stats.get_stats()

        scraped = stats.get("item_scraped_count", 0)
        errors = stats.get("log_count/ERROR", 0)
        warnings = stats.get("log_count/WARNING", 0)
        duplicates = stats.get("dupefilter/filtered", 0)
        pages_crawled = stats.get("response_received_count", 0)

        message = (
            "\n--- SCRAPY SUMMARY LOG ---\n"
            f"Spider: {spider.name}\n"
            f"Total Pages Crawled: {pages_crawled}\n"
            f"Total Items Scraped: {scraped}\n"
            f"Duplicates Skipped: {duplicates}\n"
            f"Warnings: {warnings}\n"
            f"Errors: {errors}\n"
            "---------------------------\n"
        )

        logging.warning(message)
        spider.logger.warning(message)


