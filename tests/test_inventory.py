from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import logger
import pytest_check as check

def test_inventory(driver):
    try:
        logger.info("Iniciando test de inventario.")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        logger.info("Navegando a la página de login.")
        driver.get("https://www.saucedemo.com/")

        logger.info("Realizando login con usuario estándar.")
        login_page.login("standard_user", "secret_sauce")
        logger.info("Login exitoso, redirigido a la página de inventario.")

        logger.info("Validando la presencia de productos en la página de inventario.")
        productos = inventory_page.obtener_productos()
        

        check.is_true(len(productos) > 0, "Error: No se encontraron productos en el inventario.")
        logger.info(f"Se encontraron {len(productos)} productos en la página de inventario.")


        check.equal(inventory_page.obtener_nombre_primer_producto(), "Sauce Labs Backpack", "Error: El nombre del primer producto no coincide.")
        check.equal(inventory_page.obtener_precio_primer_producto(), "$29.99", "Error: El precio del primer producto no coincide.")
        logger.info("Validación de nombre y precio del primer producto finalizada.")


        check.is_true(inventory_page.obtener_menu_visible(), "Error: El menú de navegación no está visible.")
        check.is_true(inventory_page.obtener_filtro_visible(), "Error: El filtro de productos no está visible.")

        logger.info("Validación de visibilidad del menú y filtro finalizada.")

    except Exception:
        logger.error("Ocurrió un error durante la ejecución del test de inventario.")
        raise   