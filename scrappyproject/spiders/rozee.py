import scrapy

class RozeeSpider(scrapy.Spider):
    name = "rozee"
    start_urls = ["https://www.rozee.pk/job/jsearch/q/Web+developer"]

    def parse(self, response):

        # Let's see what Scrapy actually receives
        print("\n\n========== PAGE TITLE ==========")
        print(response.css("title::text").get())

        print("\n========== ALL TEXT ON PAGE ==========")
        print(response.text[:3000])  # first 3000 characters only

        print("\n========== JOB TITLES FOUND ==========")
        # Try some common selectors
        jobs1 = response.css("h2::text").getall()
        jobs2 = response.css("h3::text").getall()
        jobs3 = response.css(".job-title::text").getall()
        jobs4 = response.css("a.title::text").getall()

        print("H2 tags found:", jobs1)
        print("H3 tags found:", jobs2)
        print(".job-title found:", jobs3)
        print("a.title found:", jobs4)

        