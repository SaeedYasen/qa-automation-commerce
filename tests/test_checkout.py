from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def login_and_add_item(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    product_page = ProductPage(driver)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.go_to_cart()
    return CartPage(driver)

def test_checkout_valid_info(driver):
    cart_page = login_and_add_item(driver)
    cart_page.click_checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_info("John", "Doe", "12345")
    checkout_page.continue_checkout()
    checkout_page.finish_checkout()
    assert "Thank you for your order!" in checkout_page.get_success_message()

def test_checkout_missing_info(driver):
    cart_page = login_and_add_item(driver)
    cart_page.click_checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_info("", "Doe", "12345")
    checkout_page.continue_checkout()
    assert "Error" in checkout_page.get_error_message()

def test_checkout_without_items(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    product_page = ProductPage(driver)
    product_page.go_to_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_info("John", "Doe", "12345")
    checkout_page.continue_checkout()
    checkout_page.finish_checkout()
    assert "Thank you for your order!" not in driver.page_source  # defect!
