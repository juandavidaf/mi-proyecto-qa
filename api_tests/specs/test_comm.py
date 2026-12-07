from api_tests import sender_stand_request, data

def test_add_comment_with_dynamic_data():

    # Preparar datos

    comment_body = {
        "body": data.generate_comment(),
        "postId": 1,
        "userId": 1
    }

    # Enviar comentario
    response = sender_stand_request.post_comment(comment_body)

    assert response.status_code == 201
    assert response.json()["body"] == comment_body["body"]