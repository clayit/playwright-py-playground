# Run all tests
pytest tests/ -v

# Run with specific browser
pytest tests/ --browser=firefox -v

# Run with HTML report
pytest tests/ --html=report.html --self-contained-html

# Run in headed mode (see browser)
pytest tests/ --headed --slowmo=500


# Run the specific test that passed
pytest sites/saucedemo/tests/test_login.py::TestSaucedemoLogin::test_valid_login -v

# Run all login tests
pytest sites/saucedemo/tests/test_login.py --verbose

# Run with more detailed output # -v -> verbose -s -> show print statement
pytest sites/saucedemo/tests/test_login.py -v -s 