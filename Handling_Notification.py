import time

from playwright.sync_api import sync_playwright

# Allow notifications
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False,args=["--start-maximized"])
#     context = browser.new_context(no_viewport=True)
#     context.grant_permissions(["notifications"])
#     page = context.new_page()
#     page.goto("https://www.justdial.com")
#     time.sleep(5)

 
# Block notification

with sync_playwright() as p:
     browser = p.chromium.launch(headless=False,args=["--start-maximized"])
     context = browser.new_context(no_viewport=True,permissions=[])
     context.clear_permissions()
     page = context.new_page()
     page.goto("https://www.justdial.com")
     time.sleep(5)