from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

def test_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "wrong_pass")
    assert "Epic sadface" in login_page.get_error_message()

def test_non_existing_user(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("fake_user", "fake_pass")
    assert "Epic sadface" in login_page.get_error_message()

def test_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("", "secret_sauce")
    assert "Epic sadface" in login_page.get_error_message()

def test_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "")
    assert "Epic sadface" in login_page.get_error_message()
