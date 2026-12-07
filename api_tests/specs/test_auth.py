from api_tests import data, sender_stand_request

def test_get_authenticated_user():

    # Iniciar sesión
    login_response = sender_stand_request.post_login(data.login_body)

    assert login_response.status_code == 200

    # Obtener token de acceso
    access_token = login_response.json()["accessToken"]

    # Encabezado de autenticación
    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    # Obtener información de usuario
    response = sender_stand_request.get_auth_me(headers)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

def test_get_authenticated_user_without_token():

    # Obtener información de usuario sin token
    response = sender_stand_request.get_auth_me({})

    assert response.status_code == 401
    assert response.json()["message"] == "Access Token is required"
