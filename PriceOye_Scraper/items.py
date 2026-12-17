import scrapy
class PriceOyeScraperItem(scrapy.Item):
    product_name = scrapy.Field()
    brand = scrapy.Field()
    price = scrapy.Field()
    colors = scrapy.Field()
    storage = scrapy.Field()
    retail_price = scrapy.Field()
    expected_price = scrapy.Field()
    rating = scrapy.Field()
    total_reviews = scrapy.Field()
    stock_status = scrapy.Field()
    stock_qty = scrapy.Field()
    url = scrapy.Field()
