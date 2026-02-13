"""Saucedemo Login Page Object"""

from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator('[data-test="error"]')
        self.login_credentials = page.locator("#login_credentials")
        self.password_credentials = page.locator(".login_password")
    
    def navigate(self):
        """Navigate to login page"""
        self.page.goto("https://www.saucedemo.com")
        return self
    
    def login(self, username: str, password: str):
        """Perform login with credentials"""
        print(f"🔑 Logging in as: '{username}'")
        
        if username:  # Only fill if not empty
            self.username_input.fill(username)
        
        if password:  # Only fill if not empty
            self.password_input.fill(password)
        
        self.login_button.click()
        return self
    
    def should_be_on_inventory_page(self):
        """Verify successful login - user is on inventory page"""
        print("🔍 Verifying user is on inventory page...")
        expect(self.page).to_have_url("**/inventory.html")
        expect(self.page.locator(".inventory_list")).to_be_visible()
        return self
    
    def should_show_error(self, expected_error: str):
        """Verify error message appears and contains expected text"""
        print(f"🔍 Verifying error message: '{expected_error[:50]}...'")
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(expected_error)
        return self
    
    def get_accepted_usernames(self):
        """Get list of accepted usernames from the page"""
        credentials_text = self.login_credentials.text_content()
        # Parse usernames (skip the header)
        lines = credentials_text.split("\n")
        usernames = [line.strip() for line in lines[1:] if line.strip()]
        return usernames
    
    def get_password_text(self):
        """Get the password text from the page"""
        return self.password_credentials.text_content()