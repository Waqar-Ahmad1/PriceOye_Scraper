import scrapy
from PriceOye_Scraper.settings import SEED_URL
from urllib.parse import unquote


class PriceOyeSpider(scrapy.Spider):
    name = "priceoye"
    allowed_domains = ["priceoye.pk"]

    def start_requests(self):
        yield scrapy.Request(
            url=SEED_URL,
            callback=self.load_products,
            meta={"page": 1}
        )

    def load_products(self, response):
        token = None

        for cookie in response.headers.getlist("Set-Cookie"):
            cookie = cookie.decode()

            if cookie.startswith("XSRF-TOKEN="):
                token = unquote(
                    cookie.split(";", 1)[0].split("=", 1)[1]
                )
                break

        if not token:
            self.logger.error("XSRF token not found")
            return

        yield scrapy.FormRequest(
            url=SEED_URL,
            formdata={
                "page": str(response.meta["page"]),
                "isScrollRequest": "1"
            },
            headers={
                "Accept": "application/json, text/plain, */*",
                "X-XSRF-TOKEN": token,
                "X-Requested-With": "XMLHttpRequest",
                "Origin": "https://priceoye.pk",
                "Referer": response.url
            },
            callback=self.parse,
            meta={
                "page": response.meta["page"]
            }
        )

    def parse(self, response):
        data = response.json()
        products = data.get("Response", {}).get("dataset", [])

        if not products:
            self.logger.info("No more products found.")
            return

        for product in products:

            brand = product.get("product_brand_slug")
            slug = product.get("product_slug")

            detail_url = f"https://priceoye.pk/mobiles/{brand}/{slug}"

            yield scrapy.Request(
                url=detail_url,
                callback=self.parse_detail,
                meta={
                    "product_name": product.get("product_title"),
                    "brand": product.get("product_brand_name"),
                    "price": product.get("lowest_price"),
                    "retail_price": product.get("retail_price"),
                    "expected_price": product.get("expected_price"),
                    "rating": product.get("average_rating"),
                    "total_reviews": product.get("total_reviews"),
                    "stock_status": product.get("stock_status"),
                    "stock_qty": product.get("stock_qty")
                }
            )

        next_page = response.meta["page"] + 1

        yield scrapy.Request(
            url=SEED_URL,
            callback=self.load_products,
            meta={"page": next_page},
            dont_filter=True
        )

    def parse_detail(self, response):
        colors = response.css('li > a.ga-dataset.MYcolors > div.title.product-color-image-thumbnail > div.color-name::text').getall()
        storage = response.css('div.product-variant > ul.sizes > li.size-item > a > span::text').getall()

        yield {
            "product_name": response.meta.get("product_name"),
            "brand": response.meta.get("brand"),
            "price": response.meta.get("price"),
            "colors": colors,
            "storage": storage,
            "retail_price": response.meta.get("retail_price"),
            "expected_price": response.meta.get("expected_price"),
            "rating": response.meta.get("rating"),
            "total_reviews": response.meta.get("total_reviews"),
            "stock_status": response.meta.get("stock_status"),
            "stock_qty": response.meta.get("stock_qty"),
            "url": response.url
        }