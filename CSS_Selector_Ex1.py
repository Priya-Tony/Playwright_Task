#Task Guru99.com - fetch input field and fill the details using fill(),then clear()
import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,args=['--start-maximized'])
    page = browser.new_page()
    page.goto("https://www.demoblaze.com/")

    company_name = page.locator("a#nava").text_content()
    print(company_name)


    con_text = page.locator("[data-target='#exampleModal']").text_content()
    print("Using attribute = ", con_text)

    starts_with_text = page.locator("a[data-target^='#ex']").text_content()
    print("Using ^ symbol like starts with =", starts_with_text)

    contains_text  = page.locator("a[data-target*='pleMod']").text_content()
    print("Using * symbol like contains =", contains_text)


    l1 = page.locator(".list-group :nth-child(3)").text_content()
    print(l1)

    l2 = page.locator("#tbodyid :nth-child(1)  :nth-child(1) :nth-child(2) :nth-child(1) :nth-child(1)").text_content()
    print(l2)

    l3 = page.locator(".list-group :nth-of-type(2)").text_content()
    print(l3)


    l4= page.locator(".list-group").first.inner_text()
    print(l4)

    time.sleep(5)