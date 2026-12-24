import scrapy
from scrapy.crawler import CrawlerProcess


class NewsSpider(scrapy.Spider):
    name = "news"
    allowed_domains = ["nexumva.com"]
    start_urls = ["https://nexumva.com"]

    def parse(self, response):
        yield {
            "title": response.css("h1::text").get(),
            "url": response.url
        }


if __name__ == "__main__":
    process = CrawlerProcess(settings={
        "FEEDS": {
            "output.json": {"format": "json"},
        },
    })
    process.crawl(NewsSpider)
    process.start()
