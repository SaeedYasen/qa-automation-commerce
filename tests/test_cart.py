from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def login_and_go_to_products(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")  
    return ProductPage(driver)

def test_add_single_item(driver):
    product_page = login_and_go_to_products(driver)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.go_to_cart()
    assert "Sauce Labs Backpack" in driver.page_source

def test_add_multiple_items(driver):
    product_page = login_and_go_to_products(driver)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.add_to_cart("Sauce Labs Bike Light")
    product_page.go_to_cart()
    assert "Sauce Labs Backpack" in driver.page_source
    assert "Sauce Labs Bike Light" in driver.page_source



def test_remove_item(driver):
    product_page = login_and_go_to_products(driver)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.go_to_cart()
    cart_page = CartPage(driver)
    cart_page.remove_item()
    assert "Sauce Labs Backpack" not in driver.page_source

