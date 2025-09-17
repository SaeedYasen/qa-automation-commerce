from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.ID, "checkout")

    def remove_item(self):
        # ننتظر زر Remove لأول منتج
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.cart_button"))
        ).click()

    def click_checkout(self):
        self.driver.find_element(*self.checkout_button).click()
