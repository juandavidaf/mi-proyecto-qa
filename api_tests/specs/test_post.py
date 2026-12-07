from api_tests import sender_stand_request, data

def test_validate_response_time_post():
    response = sender_stand_request.get_post()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() * 1000 < data.MAX_RESPONSE_TIME