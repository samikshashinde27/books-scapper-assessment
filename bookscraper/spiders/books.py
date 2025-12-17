import scrapy
from bookscraper.items import BookscraperItem
from scrapy.exceptions import CloseSpider

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    # page_limit = 5          # scrape only 5 pages (change as needed)
    # current_page = 1

    # ---------------------------------------------------------
    # SAFE PAGE FETCH
    # ---------------------------------------------------------
    def fetch_page(self, response):
        if response.status != 200:
            self.logger.error(f"Bad status: {response.status} at {response.url}")
            raise CloseSpider(f"Website returned status: {response.status}")
        return response

    # ---------------------------------------------------------
    def parse(self, response):
        response = self.fetch_page(response)
        self.logger.info(f"Scraping page: {response.url}")

        books = response.css("article.product_pod")

        if not books:
            self.logger.error(f"Structure changed No book elements at {response.url}")
            return

        for book in books:
            yield self.extract_book_data(book)

        
        # ---------------------------------------------------------
        # STOP IF PAGE LIMIT REACHED
        # ---------------------------------------------------------
        # if self.current_page >= self.page_limit:
        #     self.logger.info(f"Reached page limit: {self.page_limit}. Stopping spider.")
        #     return  # stop pagination


        next_page = response.css("li.next a::attr(href)").get()

        if next_page:
            # self.current_page += 1
            yield response.follow(next_page, callback=self.parse)

    # ---------------------------------------------------------
    def extract_book_data(self, book):
        item = BookscraperItem()

        try:
            item["Title"] = book.css("h3 a::attr(title)").get(default="N/A")
            item["Price"] = book.css(".price_color::text").get(default="N/A")

            availability_text = "".join(book.css(".availability::text").getall()).strip()
            item["Availability"] = "In stock" in availability_text

            rating_class = book.css("p.star-rating::attr(class)").get()
            if rating_class:
                rating = rating_class.replace("star-rating", "").strip()
            else:
                rating = "N/A"

            item["Rating"] = rating

        except Exception as e:
            self.logger.error(f"Error extracting book: {e}")
            item["Title"] = "N/A"
            item["Price"] = "N/A"
            item["Availability"] = False
            item["Rating"] = "N/A"

        return item
