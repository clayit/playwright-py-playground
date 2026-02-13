"""Saucedemo Inventory Page Object"""

from playwright.sync_api import Page, expect

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_container = page.locator("#inventory_container")
        self.inventory_list = page.locator(".inventory_list")
        self.inventory_items = page.locator(".inventory_item")
        self.cart_link = page.locator(".shopping_cart_link")
        self.burger_menu = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")
    
    def logout(self):
        """Perform logout action"""
        print("🚪 Logging out...")
        self.burger_menu.click()
        self.logout_link.click()
        expect(self.page).to_have_url("**/")
        print("✅ Logged out successfully")
        return self
    
    def is_inventory_displayed(self):
        """Check if inventory page is displayed"""
        return self.inventory_list.is_visible()