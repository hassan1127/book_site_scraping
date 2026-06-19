import scrapy
import re

class MustakbilSpider(scrapy.Spider):
    name = "mustakbil"

    # Scrape multiple categories at once for MORE jobs!
    start_urls = [
        "https://www.mustakbil.com/jobs/pakistan/information-technology",
        "https://www.mustakbil.com/jobs/pakistan/advertising-marketing-public-relations",
        "https://www.mustakbil.com/jobs/pakistan/sales",
    ]

    def parse(self, response):

        # Every job card on the listing page
        for job in response.css("li, div"):

            title = job.css("h3 a::text").get()
            if not title:
                continue  # skip non-job blocks

            title    = title.strip()
            company  = job.css("span[data-icon='business']::text, *:contains('business') + *::text").get()
            location = job.css("span[data-icon='place']::text").get()
            salary   = job.css("*::text").re_first(r"PKR[\s\d,–-]+")
            job_type = job.css("*::text").re_first(r"Full Time|Part Time|Remote|Freelance|Contract|Internship")
            shift    = job.css("*::text").re_first(r"Morning Shift|Evening Shift|Night Shift|On Rotation")
            exp      = job.css("*::text").re_first(r"[\d<>]+\s*Year[s]?|Fresh|< 1 Year")
            url      = job.css("h3 a::attr(href)").get()

            # Get all text in this job block for regex fallbacks
            block_text = " ".join(job.css("*::text").getall())

            # Better salary extraction
            if not salary:
                match = re.search(r"PKR\s*[\d,]+\s*[-–]\s*[\d,]+", block_text)
                salary = match.group(0) if match else "N/A"

            # Better company extraction
            if not company:
                match = re.search(r"business\s*\n*\s*(.+?)\n", block_text)
                company = match.group(1).strip() if match else "N/A"

            yield {
                "title"   : title,
                "company" : company.strip() if company else "N/A",
                "location": location.strip() if location else "N/A",
                "salary"  : salary.strip() if salary else "N/A",
                "job_type": job_type or "N/A",
                "shift"   : shift or "N/A",
                "exp"     : exp or "N/A",
                "url"     : "https://www.mustakbil.com" + url if url else "N/A",
            }

        # ── Pagination ──
        # Try ?page=N pattern
        current_url = response.url
        match = re.search(r"[?&]page=(\d+)", current_url)
        current_page = int(match.group(1)) if match else 1
        next_page = current_page + 1

        # Build next page URL
        if "?" in current_url:
            next_url = re.sub(r"page=\d+", f"page={next_page}", current_url)
            if "page=" not in current_url:
                next_url = current_url + f"&page={next_page}"
        else:
            next_url = current_url + f"?page={next_page}"

        # Only continue if this page had jobs
        jobs_found = response.css("h3 a").getall()
        if jobs_found and current_page < 10:  # max 10 pages per category
            yield response.follow(next_url, self.parse)