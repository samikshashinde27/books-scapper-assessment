import scrapy 

class BookscraperItem(scrapy.Item):
    Title = scrapy.Field()
    Price = scrapy.Field()
    Availability = scrapy.Field()
    Rating = scrapy.Field()
