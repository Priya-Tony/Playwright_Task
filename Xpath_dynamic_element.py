import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False, args=['--start-maximized'])
    #context = browser.new_context(viewport=None)
    page = browser.new_page(viewport=None)
    page.goto("https://register.rediff.com/register/register.php?FormName=user_details")

    # starts-with attribute
    page.locator("//input[starts-with(@name,'name')]").type("Priya")
    time.sleep(5)

    # contains attribute
    page.locator("//input[contains(@name,'firm_pass')]").fill("Priya@123")

    time.sleep(5)
    page.close()
    browser.close()

