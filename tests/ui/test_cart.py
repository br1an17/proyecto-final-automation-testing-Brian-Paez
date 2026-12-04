import json
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import get_logger

logger = get_logger("test_cart")


def test_agregar_mochila_al_carrito(driver):
    with open("data/ui_users.json", encoding="utf-8") as f:
        users = json.load(f)

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(users["valid_user"]["username"], users["valid_user"]["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"
    logger.info("Test de agregar mochila al carrito aprobado")
