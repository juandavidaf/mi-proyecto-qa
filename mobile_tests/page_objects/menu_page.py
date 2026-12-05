from appium.webdriver.common.appiumby import AppiumBy

class MenuPage:

    # Botón de menú lateral
    menu_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "View menu"
    )

    # Botón para abrir formulario de Login
    open_login_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "Login Menu Item"
    )