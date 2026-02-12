import os
from playwright.sync_api import sync_playwright

def verify_interaction():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Get absolute path to the file
        file_path = os.path.abspath("pomegranate-shop/index.html")
        page.goto(f"file://{file_path}")

        # Handle dialog
        page.on("dialog", lambda dialog: dialog.accept())

        # Click add to cart
        buttons = page.locator(".add-to-cart")
        count = buttons.count()
        print(f"Found {count} add to cart buttons")

        if count > 0:
            buttons.first.click()
            print("Clicked first add to cart button")

        # Take screenshot of products section
        element = page.locator("#products")
        element.screenshot(path="verification/products.png")
        print("Screenshot saved to verification/products.png")

        browser.close()

if __name__ == "__main__":
    verify_interaction()
