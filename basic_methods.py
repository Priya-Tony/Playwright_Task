from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.fb.com")
    time.sleep(5)
    page.goto("https://www.google.com")
    time.sleep(5)
    page.go_back()
    time.sleep(5)
    page.go_forward()
    time.sleep(5)
    page.reload()
    time.sleep(5)
    browser.close()