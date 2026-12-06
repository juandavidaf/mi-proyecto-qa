from appium.webdriver.common.appiumby import AppiumBy

class ProductPage:

    # Contador del carrito
    cart_counter = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/cartTV"
    )

    # Colores disponibles
    color_options = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/colorIV"
    )

    # Botón Add to cart
    add_to_cart_button = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/cartBt"
    )

    # Descripción del producto
    product_description = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/descTV"
    )