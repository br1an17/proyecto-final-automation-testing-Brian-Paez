import json
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger import get_logger

logger = get_logger("test_checkout_validation")


def test_validacion_nombre_obligatorio_en_checkout(driver):
    with open("data/ui_users.json", encoding="utf-8") as f:
        users = json.load(f)

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(users["valid_user"]["username"], users["valid_user"]["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_information("", users["checkout_info"]["last_name"], users["checkout_info"]["postal_code"])
    checkout_page.continue_checkout()

    assert "First Name is required" in checkout_page.get_error_message()
    logger.info("Test de validacion de nombre en checkout aprobado")
