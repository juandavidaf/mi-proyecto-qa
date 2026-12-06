from mobile_tests.test_data import users

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from mobile_tests.page_objects.menu_page import MenuPage
from mobile_tests.page_objects.login_page import LoginPage
from mobile_tests.page_objects.catalog_page import CatalogPage


# Caso de prueba AM-01
def test_login_with_valid_credentials(driver):
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)

    # Abrir formulario de inicio de sesión
    menu_page.open_login_form()

    # Introducir credenciales válidas
    login_page.enter_username(users.valid_user["username"])
    login_page.enter_password(users.valid_user["password"])

    # Enviar formulario
    login_page.tap_login()

    # Comprobar que se muestra el catálogo
    products = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(CatalogPage.product_images)
    )
    assert len(products) > 0

    # Comprobar que se muestra la opción Log Out
    assert menu_page.is_logout_option_visible()


# Caso de prueba AM-02
def test_login_with_empty_username(driver):
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)

    # Abrir formulario de inicio de sesión
    menu_page.open_login_form()

    # Introducir contraseña dejando Username vacío
    login_page.enter_password(users.valid_user["password"])

    # Enviar formulario
    login_page.tap_login()

    # Verificar mensaje de error
    username_error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            login_page.username_error_message
        )
    )
    assert username_error.text == "Username is required"

    # Verificar ícono de error
    username_error_icon = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            login_page.username_error_icon
        )
    )
    assert username_error_icon.is_displayed()


# Caso de prueba AM-03
def test_login_with_empty_password(driver):
    menu_page = MenuPage(driver)
    login_page = LoginPage(driver)

    # Abrir formulario de inicio de sesión
    menu_page.open_login_form()

    # Introducir Username dejando Password vacío
    login_page.enter_username(users.valid_user["username"])

    # Enviar formulario
    login_page.tap_login()

    # Verificar mensaje de error
    password_error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            login_page.password_error_message
        )
    )
    assert password_error.text == "Enter Password"

    # Verificar icono de error
    password_error_icon = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            login_page.password_error_icon
        )
    )
    assert password_error_icon.is_displayed()


