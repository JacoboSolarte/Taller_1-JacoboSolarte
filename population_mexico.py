
import scrapy
from scrapy.crawler import CrawlerProcess


class PopulationSpider(scrapy.Spider):
    name = "population"
    allowed_domains = ["worldometers.info"]
    start_urls = ["https://www.worldometers.info/world-population/mexico-population/"]

    def parse(self, response):
        table = response.xpath('//table[contains(@class,"table")]')[0]

        for row in table.xpath(".//tbody/tr"):
            yield {
                "Year": row.xpath(".//td[1]/text()").get(default="").strip(),
                "World Population": row.xpath(".//td[2]/text()").get(default="").strip(),
                "Yearly Change": row.xpath(".//td[3]/text()").get(default="").strip(),
                "Net Change": row.xpath(".//td[4]/text()").get(default="").strip(),
                "Density (P/Km²)": row.xpath(".//td[5]/text()").get(default="").strip(),
                "Urban Pop %": row.xpath(".//td[6]/text()").get(default="").strip(),
                "Urban Population": row.xpath(".//td[7]/text()").get(default="").strip(),
            }


if __name__ == "__main__":
    process = CrawlerProcess(settings={
        "FEEDS": {
            "poblacion_mexico.csv": {"format": "csv"},
        },
        "DOWNLOAD_DELAY": 1,  
        "USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", 
    })

    process.crawl(PopulationSpider)
    process.start()
