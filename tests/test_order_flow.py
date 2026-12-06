from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger()

def test_complete_order(driver):
    logger.info("Running test_valid_login_page")
    login_page = LoginPage(driver)
    login_page.open_url("https://www.saucedemo.com/")
    login_page.login("standard_user","secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"
    inventory_page.open_cart()

    checkout_page = CheckoutPage(driver)
    checkout_page.start_checkout("stalin", "k", "614602")
    confirmation = checkout_page.finish_checkout()
    assert "Thank you for your order!" in confirmation