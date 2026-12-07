from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from mobile_tests.page_objects.menu_page import MenuPage
from mobile_tests.page_objects.login_page import LoginPage
from mobile_tests.page_objects.catalog_page import CatalogPage
from mobile_tests.page_objects.product_page import ProductPage
from mobile_tests.test_data import users


# Caso de prueba AM-04
def test_navigation_from_catalog_to_product_detail(driver):
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)
    product_page = ProductPage(driver)

    # Abrir formulario de inicio de sesión
    menu_page.open_login_form()

    # Introducir credenciales
    login_page.enter_username(users.valid_user["username"])
    login_page.enter_password(users.valid_user["password"])
    login_page.tap_login()

    # Esperar a que se cargue el catálogo
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            CatalogPage.product_images
        )
    )

    # Seleccionar el primer producto
    catalog_page = CatalogPage(driver)
    catalog_page.select_first_product()

    # Hacer scroll down
    product_page.scroll_down()

    # Verificar opciones de color
    colors = product_page.get_color_options()
    assert len(colors) > 0

    # Verificar botón Add to cart
    add_to_cart = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            product_page.add_to_cart_button
        )
    )
    assert add_to_cart.is_displayed()

    # Verificar descripción del producto
    description = product_page.get_product_description()
    assert description.strip() != ""

# Caso de prueba AM-05
def test_add_product_to_cart(driver):
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)
    product_page = ProductPage(driver)

    # Abrir formulario de inicio de sesión
    menu_page.open_login_form()

    # Introducir credenciales
    login_page.enter_username(users.valid_user["username"])
    login_page.enter_password(users.valid_user["password"])
    login_page.tap_login()

    # Esperar a que se cargue el catálogo
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            CatalogPage.product_images
        )
    )

    # Seleccionar el primer producto
    catalog_page = CatalogPage(driver)
    catalog_page.select_first_product()

    # Hacer scroll down
    product_page.scroll_down()

    # Tocar el botón Add to cart
    product_page.tap_add_to_cart()

    # Verificar que el contador cambie a 1
    assert product_page.get_cart_counter() == "1"
