import os
from playwright.sync_api import sync_playwright

def verify_homepage():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Get absolute path to the file
        file_path = os.path.abspath("pomegranate-shop/index.html")
        page.goto(f"file://{file_path}")

        # Verify title
        title = page.title()
        print(f"Page title: {title}")
        assert title == "Pomegranate Paradise"

        # Verify hero section
        hero_text = page.locator(".hero h2").inner_text()
        print(f"Hero text: {hero_text}")
        assert "Ruby Jewel" in hero_text

        # Take screenshot
        screenshot_path = "verification/homepage.png"
        page.screenshot(path=screenshot_path, full_page=True)
        print(f"Screenshot saved to {screenshot_path}")

        browser.close()

if __name__ == "__main__":
    verify_homepage()
