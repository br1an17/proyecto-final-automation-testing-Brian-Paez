import json
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.logger import get_logger

logger = get_logger("test_cart_contents")


def test_visualizar_producto_en_carrito(driver):
    with open("data/ui_users.json", encoding="utf-8") as f:
        users = json.load(f)

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(users["valid_user"]["username"], users["valid_user"]["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.get_item_name() == "Sauce Labs Backpack"
    logger.info("Test de contenido del carrito aprobado")
