from selenium.webdriver.common.by import By

class ProductPage:
    def __init__(self, driver):
        self.driver = driver
        self.inventory_container = (By.ID, "inventory_container")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def add_to_cart(self, item_name):
        item_locator = (By.XPATH, f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button")
        self.driver.find_element(*item_locator).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_icon).click()
