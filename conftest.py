"""Global pytest fixtures and configuration"""

import pytest
import os
from datetime import datetime
from playwright.sync_api import sync_playwright, Page
from typing import Generator, Dict, Any

# Browser configuration
BROWSER_TYPES = ["chromium", "firefox", "webkit"]
VIEWPORTS = {
    "desktop": {"width": 1920, "height": 1080},
    "laptop": {"width": 1366, "height": 768},
    "tablet": {"width": 768, "height": 1024},
    "mobile": {"width": 375, "height": 667}
}

@pytest.fixture(scope="session")
def browser_context():
    """Shared browser setup for all tests"""
    with sync_playwright() as p:
        # Get browser type from env or default to chromium
        browser_type = os.getenv("BROWSER", "chromium")
        headless = os.getenv("HEADLESS", "False").lower() == "true"
        slow_mo = int(os.getenv("SLOW_MO", "0"))
        
        # Launch appropriate browser
        if browser_type == "firefox":
            browser = p.firefox.launch(headless=headless, slow_mo=slow_mo)
        elif browser_type == "webkit":
            browser = p.webkit.launch(headless=headless, slow_mo=slow_mo)
        else:
            browser = p.chromium.launch(headless=headless, slow_mo=slow_mo)
        
        # Create context with default viewport
        context = browser.new_context(
            viewport=VIEWPORTS[os.getenv("VIEWPORT", "desktop")],
            ignore_https_errors=True
        )
        
        yield context
        browser.close()

@pytest.fixture
def page(browser_context):
    """Basic page fixture"""
    page = browser_context.new_page()
    yield page
    page.close()

# Site-specific fixtures
@pytest.fixture
def saucedemo_page(page: Page) -> Generator[Page, None, None]:
    """Fixture for Saucedemo tests"""
    print("\n🔄 Navigating to Saucedemo...")
    page.goto("https://www.saucedemo.com")
    yield page
    print("✅ Saucedemo test completed")

@pytest.fixture
def demoqa_page(page: Page) -> Generator[Page, None, None]:
    """Fixture for DemoQA tests"""
    print("\n🔄 Navigating to DemoQA...")
    page.goto("https://demoqa.com")
    yield page
    print("✅ DemoQA test completed")

@pytest.fixture
def orangehrm_page(page: Page) -> Generator[Page, None, None]:
    """Fixture for OrangeHRM tests"""
    print("\n🔄 Navigating to OrangeHRM...")
    page.goto("https://opensource-demo.orangehrmlive.com/")
    yield page
    print("✅ OrangeHRM test completed")

# Screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        # Get page instance if available
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            # Create screenshots directory if it doesn't exist
            screenshots_dir = "reports/failures"
            os.makedirs(screenshots_dir, exist_ok=True)
            
            # Take screenshot
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"{screenshots_dir}/{item.name}_{timestamp}.png"
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"\n📸 Screenshot saved: {screenshot_path}")

# Session start and end
@pytest.fixture(scope="session", autouse=True)
def session_setup():
    """Run once before all tests"""
    print("\n" + "="*60)
    print("🎯 Starting Playwright Test Session")
    print("="*60)
    print(f"📊 Browser: {os.getenv('BROWSER', 'chromium')}")
    print(f"📐 Viewport: {os.getenv('VIEWPORT', 'desktop')}")
    print(f"🔄 Headless: {os.getenv('HEADLESS', 'False')}")
    print("="*60)
    yield
    print("\n" + "="*60)
    print("🏁 Test Session Completed")
    print("="*60)
