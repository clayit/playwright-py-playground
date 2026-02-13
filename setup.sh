#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Print banner
echo -e "${BLUE}"
echo '╔══════════════════════════════════════════════════════════════╗'
echo '║     Playwright Python Multi-Site Test Project Generator     ║'
echo '╚══════════════════════════════════════════════════════════════╝'
echo -e "${NC}"

# Get project name from user
#read -p "Enter project name [playwright-py-playground]: " PROJECT_NAME
#PROJECT_NAME=${PROJECT_NAME:-playwright-py-playground}

# Create project directory
#echo -e "${YELLOW}📁 Creating project: $PROJECT_NAME${NC}"
#mkdir -p "$PROJECT_NAME"
#cd "$PROJECT_NAME"

# Create directory structure
echo -e "${YELLOW}📁 Creating directory structure...${NC}"

# Main directories
mkdir -p sites/{saucedemo,demoqa,orangehrm}/{pages,tests,data}
mkdir -p common
mkdir -p reports/{saucedemo,demoqa,orangehrm,failures}
mkdir -p utils
mkdir -p config
mkdir -p scripts

# Create __init__.py files
touch sites/__init__.py
touch common/__init__.py
touch utils/__init__.py
touch config/__init__.py

# Create __init__.py for each site
for site in saucedemo demoqa orangehrm; do
    touch sites/$site/__init__.py
    touch sites/$site/pages/__init__.py
    touch sites/$site/tests/__init__.py
    touch sites/$site/data/__init__.py
done

echo -e "${GREEN}✅ Directory structure created${NC}"

# Create requirements.txt
echo -e "${YELLOW}📝 Creating requirements.txt...${NC}"
cat > requirements.txt << 'EOF'
# Core dependencies
playwright==1.40.0
pytest==7.4.3
pytest-playwright==0.4.3

# Reporting and parallel execution
pytest-xdist==3.5.0
pytest-html==4.1.1
pytest-rerunfailures==12.0
allure-pytest==2.13.2

# Utilities
python-dotenv==1.0.0
faker==20.1.0
pyyaml==6.0.1

# Data validation
pydantic==2.5.0
EOF

echo -e "${GREEN}✅ requirements.txt created${NC}"

# Create pytest.ini
echo -e "${YELLOW}📝 Creating pytest.ini...${NC}"
cat > pytest.ini << 'EOF'
[pytest]
# Test discovery
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# Default options
addopts = 
    -v
    --tb=short
    --strict-markers
    --maxfail=2
    --html=reports/report_{nodeid}.html
    --self-contained-html
    --capture=tee-sys

# Markers for different sites
markers =
    saucedemo: Tests for Saucedemo site
    demoqa: Tests for DemoQA site
    orangehrm: Tests for OrangeHRM site
    smoke: Quick sanity tests
    regression: Full regression tests
    api: API tests
    ui: UI tests
    performance: Performance tests
    visual: Visual regression tests

# Test paths
testpaths = sites

# Logging
log_cli = true
log_cli_level = INFO
log_cli_format = %(asctime)s [%(levelname)s] %(message)s
log_cli_date_format = %Y-%m-%d %H:%M:%S

# Failure report
junit_family = xunit2
junit_suite_name = playwright_tests
EOF

echo -e "${GREEN}✅ pytest.ini created${NC}"

# Create conftest.py
echo -e "${YELLOW}📝 Creating conftest.py...${NC}"
cat > conftest.py << 'EOF'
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
EOF

echo -e "${GREEN}✅ conftest.py created${NC}"

# Create .env file
echo -e "${YELLOW}📝 Creating .env file...${NC}"
cat > .env << 'EOF'
# Browser settings
BROWSER=chromium        # chromium, firefox, webkit
HEADLESS=False
SLOW_MO=0              # Slow down operations by ms
VIEWPORT=desktop       # desktop, laptop, tablet, mobile

# Timeouts
DEFAULT_TIMEOUT=30000
NAVIGATION_TIMEOUT=30000

# Test data
DEFAULT_PASSWORD=secret_sauce
ADMIN_USERNAME=Admin
ADMIN_PASSWORD=admin123

# API settings
API_BASE_URL=https://api.example.com
API_TIMEOUT=5000
EOF

echo -e "${GREEN}✅ .env file created${NC}"

# Create README.md
echo -e "${YELLOW}📝 Creating README.md...${NC}"
cat > README.md << 'EOF'
# 🎭 Playwright Python Multi-Site Test Framework

A comprehensive test automation framework using Playwright with Python, supporting multiple websites.

## 📋 Prerequisites

- Python 3.8+
- pip
- Node.js (for Playwright browsers)

## 🚀 Quick Start

1. **Clone and setup**
```bash
# Make the setup script executable
chmod +x scripts/setup.sh
./scripts/setup.sh