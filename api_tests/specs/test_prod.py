from api_tests import sender_stand_request, schemas
from jsonschema import validate

def test_product_response_matches_schema():
    response = sender_stand_request.get_product()

    assert response.status_code == 200
    validate(instance=response.json(), schema=schemas.PRODUCT_SCHEMA)
