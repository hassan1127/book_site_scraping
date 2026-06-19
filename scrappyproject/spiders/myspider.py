import scrapy

class BookSpider(scrapy.Spider):
    name = "myspider"
    start_urls = ["https://www.rozee.pk/mm-solutions-full-stack-developer-jobs-1856332"]

    def parse(self, response):

        for book in response.css("article.product_pod"):
            yield {
                "title"  : book.css("h3 a::attr(title)").get(),
                "price"  : book.css("p.price_color::text").get(),
                "rating" : book.css("p.star-rating::attr(class)").get(),
                "image"  : book.css("img::attr(src)").get(),
            }

        next_page = response.css("li.next a::attr(href)").get()

        if next_page:
            yield response.follow(next_page, self.parse)