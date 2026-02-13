"""Saucedemo Login Tests"""

import pytest
from sites.saucedemo.pages.login_page import LoginPage

# Test data
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
LOCKED_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PERFORMANCE_USER = "performance_glitch_user"

@pytest.mark.saucedemo
@pytest.mark.smoke
class TestSaucedemoLogin:
    """Test suite for Saucedemo login functionality"""
    
    def test_valid_login(self, saucedemo_page):
        """
        Test Case: Valid login with standard_user
        Steps:
        1. Navigate to Saucedemo login page
        2. Enter valid username: standard_user
        3. Enter valid password: secret_sauce
        4. Click login button
        Expected: User should be redirected to inventory page
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login(VALID_USERNAME, VALID_PASSWORD)
        
        # Assert
        login_page.should_be_on_inventory_page()
        print("✅ Valid login test passed - Successfully logged in to inventory page")
    
    def test_locked_out_user(self, saucedemo_page):
        """
        Test Case: Login with locked_out_user
        Steps:
        1. Navigate to Saucedemo login page
        2. Enter username: locked_out_user
        3. Enter password: secret_sauce
        4. Click login button
        Expected: Error message should appear indicating user is locked out
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login(LOCKED_USER, VALID_PASSWORD)
        
        # Assert
        expected_error = "Epic sadface: Sorry, this user has been locked out."
        login_page.should_show_error(expected_error)
        print("✅ Locked out user test passed - Correct error message displayed")
    
    def test_invalid_password(self, saucedemo_page):
        """
        Test Case: Login with invalid password
        Steps:
        1. Navigate to Saucedemo login page
        2. Enter valid username: standard_user
        3. Enter invalid password: wrong_password
        4. Click login button
        Expected: Error message should appear indicating invalid credentials
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login(VALID_USERNAME, "wrong_password")
        
        # Assert
        expected_error = "Epic sadface: Username and password do not match any user in this service"
        login_page.should_show_error(expected_error)
        print("✅ Invalid password test passed - Correct error message displayed")
    
    def test_empty_username(self, saucedemo_page):
        """
        Test Case: Login with empty username
        Steps:
        1. Navigate to Saucedemo login page
        2. Leave username empty
        3. Enter valid password
        4. Click login button
        Expected: Error message should appear indicating username is required
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login("", VALID_PASSWORD)
        
        # Assert
        expected_error = "Epic sadface: Username is required"
        login_page.should_show_error(expected_error)
        print("✅ Empty username test passed - Correct error message displayed")
    
    def test_empty_password(self, saucedemo_page):
        """
        Test Case: Login with empty password
        Steps:
        1. Navigate to Saucedemo login page
        2. Enter valid username
        3. Leave password empty
        4. Click login button
        Expected: Error message should appear indicating password is required
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login(VALID_USERNAME, "")
        
        # Assert
        expected_error = "Epic sadface: Password is required"
        login_page.should_show_error(expected_error)
        print("✅ Empty password test passed - Correct error message displayed")
    
    def test_empty_credentials(self, saucedemo_page):
        """
        Test Case: Login with empty username and password
        Steps:
        1. Navigate to Saucedemo login page
        2. Leave both fields empty
        3. Click login button
        Expected: Error message should appear indicating username is required
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login("", "")
        
        # Assert
        expected_error = "Epic sadface: Username is required"
        login_page.should_show_error(expected_error)
        print("✅ Empty credentials test passed - Correct error message displayed")
    
    @pytest.mark.parametrize("username", [
        "standard_user",
        "problem_user", 
        "performance_glitch_user",
        "error_user",
        "visual_user"
    ])
    def test_multiple_valid_users(self, saucedemo_page, username):
        """
        Test Case: Login with multiple valid users
        Steps:
        1. Navigate to Saucedemo login page
        2. Enter username from parameter
        3. Enter valid password
        4. Click login button
        5. Logout for next user
        Expected: Each valid user should successfully log in
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Act
        login_page.login(username, VALID_PASSWORD)
        
        # Assert
        login_page.should_be_on_inventory_page()
        print(f"✅ User '{username}' logged in successfully")
        
        # Cleanup - Logout for next test iteration
        from sites.saucedemo.pages.inventory_page import InventoryPage
        inventory_page = InventoryPage(saucedemo_page)
        inventory_page.logout()
    
    def test_login_page_elements(self, saucedemo_page):
        """
        Test Case: Verify all login page elements are present
        Steps:
        1. Navigate to Saucedemo login page
        2. Check for presence of all expected elements
        Expected: All login page elements should be visible
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Assert all elements are visible
        assert login_page.username_input.is_visible(), "Username input should be visible"
        assert login_page.password_input.is_visible(), "Password input should be visible"
        assert login_page.login_button.is_visible(), "Login button should be visible"
        assert login_page.login_credentials.is_visible(), "Login credentials section should be visible"
        assert login_page.password_credentials.is_visible(), "Password credentials section should be visible"
        
        print("✅ All login page elements are present and visible")
    
    def test_password_masking(self, saucedemo_page):
        """
        Test Case: Verify password field masks input
        Steps:
        1. Navigate to Saucedemo login page
        2. Type in password field
        Expected: Password input should be masked (type='password')
        """
        # Arrange
        login_page = LoginPage(saucedemo_page)
        
        # Assert
        input_type = login_page.password_input.get_attribute("type")
        assert input_type == "password", f"Expected password field type 'password', got '{input_type}'"
        
        print("✅ Password field correctly masks input")