import time

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://www.rediff.com")
    links = page.locator("a")
    link_count = links.count()
    print(link_count)
    time.sleep(5)
    '''for i in range(link_count):
       all_heading  = links.nth(i).text_content()
       print(all_heading)'''

    '''for i in range(link_count):
        all_urls = links.nth(i).get_attribute("href")
        print(all_urls)'''

    '''for i in range(link_count):
       print(links.nth(i).text_content(), "==>", links.nth(i).get_attribute("href"))'''
