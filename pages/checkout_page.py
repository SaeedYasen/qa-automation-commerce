from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.postal_code = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.finish_button = (By.ID, "finish")
        self.error_message = (By.CSS_SELECTOR, "h3[data-test='error']")
        self.success_message = (By.CLASS_NAME, "complete-header")

    def fill_info(self, first, last, code):
        self.driver.find_element(*self.first_name).send_keys(first)
        self.driver.find_element(*self.last_name).send_keys(last)
        self.driver.find_element(*self.postal_code).send_keys(code)

    def continue_checkout(self):
        self.driver.find_element(*self.continue_button).click()

    def finish_checkout(self):
        self.driver.find_element(*self.finish_button).click()

    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text

    def get_success_message(self):
        return self.driver.find_element(*self.success_message).text
