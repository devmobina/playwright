from playwright.sync_api import sync_playwright
from time import sleep

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")

    page = browser.new_page()
    page.goto("https://torob.com")
    page.get_by_text("لپ‌تاپ، کامپیوتر، اداری").click()
    page.get_by_role("link", name="لپ تاپ ایسوس").click()
    sleep(5)
    for _ in range(5):
        page.mouse.wheel(0, 1000)
        sleep(2)
    products = page.locator("div.ProductCard_desktop_card__SV3LG")
    count = products.count()
    print("تعداد آیتم های پیدا شده: ", count)

    for i in range(count):
        product = products.nth(i)
        name = product.locator("h2.ProductCard_desktop_product-name__JwqeK")
        price = product.locator("div.ProductCard_desktop_product-price-text__y20OV")
        shop = product.locator("div.ProductCard_desktop_shops__mbtsF")
        price_text = (
            price.first.inner_text().strip() if price.count() > 0 else "ناموجود"
        )
        name_text = name.first.inner_text().strip() if name.count() > 0 else "ناموجود"
        shop_text = shop.first.inner_text().strip() if shop.count() > 0 else "ناموجود"

        print("-" * 20)
        print(f"نام محصول: {name_text}")
        print(f"قیمت: {price_text}")
        print(f"فروشگاه: {shop_text}")
    page.pause()
