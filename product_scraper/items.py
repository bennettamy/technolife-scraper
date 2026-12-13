# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ProductScraperItem(scrapy.Item):
    name = scrapy.Field()
    url = scrapy.Field()
    code = scrapy.Field()
    price = scrapy.Field()
    discount = scrapy.Field()
