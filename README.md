# 🎭 Playwright Python Multi-Site Test Framework

A comprehensive test automation framework using Playwright with Python, supporting multiple websites.


# FIXED PROJECT

 **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

**Activate your virtual environment** (you should have done this already):

   ```bash
   source .venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Run tests EXAMPLES:

### Run the specific test that passed
pytest sites/saucedemo/tests/test_login.py::TestSaucedemoLogin::test_valid_login -v

### Run all login tests
pytest sites/saucedemo/tests/test_login.py --verbose

### Run with more detailed output # -v -> verbose -s -> show print statement
pytest sites/saucedemo/tests/test_login.py -v -s 



# SETUP SECTION

## 📋 Prerequisites

- Python 3.8+
- pip
- Node.js (for Playwright browsers)

## pyenv - install python locally
```
curl https://pyenv.run | bash
```
In case `virtualenv` is not installed
``` 
pip install virtualenv 
```
*or*
```
pip install virtualenv --break-system-packages
```

### Setup Inside of the project
```
virtualenv .venv 
```

## Inside of the project 

1. **Activate your virtual environment** (you should have done this already):

   ```bash
   source .venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Quick Start

1. **Clone and setup**
```bash
# Make the setup script executable
chmod +x scripts/setup.sh
./scripts/setup.sh

sites/saucedemo/
├── pages/                    # The "HOW" - Implementation details The pages/ directory contains Page Object Models (POM). 
│   ├── login_page.py        # How to interact with login page
│   ├── inventory_page.py     # How to interact with products page
│   └── cart_page.py          # How to interact with cart page
│
└── tests/                    # The "WHAT" - Test scenarios
    ├── test_login.py         # What login scenarios to test
    ├── test_inventory.py     # What product scenarios to test
    └── test_cart.py          # What cart scenarios to test