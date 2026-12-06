from appium.webdriver.common.appiumby import AppiumBy

class LoginPage:

    # Campo Username
    username_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameET"
    )

    # Campo Password
    password_field = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordET"
    )

    # Botón Login
    login_button = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginBtn"
    )

    # Ícono de error del campo Username
    username_error_icon = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/usernameErrorIV"
    )

    # Mensaje de error del campo Username
    username_error_message = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameErrorTV"
    )

    # Icono de error del campo Password
    password_error_icon = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordErrorIV"
    )

    # Mensaje de error del campo Password
    password_error_message = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordErrorTV"
    )