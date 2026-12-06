from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import pytest
from utils.logger import get_logger
from utils.csv_reader import read_csv

logger = get_logger()


def test_valid_login_page(driver):
    logger.info("Running test_valid_login_page")
    login_page = LoginPage(driver)
    login_page.open_url("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert "Products" in inventory_page.get_page_title()


def test_locked_out_user_login(driver):
    login_page = LoginPage(driver)
    login_page.open_url("https://www.saucedemo.com/")
    login_page.login("locked_out_user", "secret_sauce")

    error_text = login_page.get_error_message()
    assert "Sorry, this user has been locked out" in error_text

@pytest.mark.parametrize("username,password,expected",read_csv())
def test_login_data(driver,username,password,expected):
    logger.info(f"Testing user: {username}, with expected: {expected}")
    login_page = LoginPage(driver)
    login_page.open_url("https://www.saucedemo.com/")
    login_page.login(username, password)

    if expected == "success":
        inventory_page = InventoryPage(driver)
        assert "Products" in inventory_page.get_page_title()
    elif expected == "locked":
        assert "locked out" in login_page.get_error_message()
    else:
        assert "do not match" in login_page.get_error_message()
