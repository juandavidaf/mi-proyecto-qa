PRODUCT_SCHEMA = {
    "type": "object",
    "required": [
        "id",
        "title",
        "price",
        "tags",
        "meta"
    ],
    "properties": {
        "id": {
            "type": "integer"
        },
        "title": {
            "type": "string",
            "minLength": 1
        },
        "price": {
            "type": "number",
            "minimum": 0
        },
        "tags": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "string"
            }
        },
        "meta": {
            "type": "object",
            "required": [
                "createdAt",
                "updatedAt",
                "barcode",
                "qrCode"
            ],
            "properties": {
                "createdAt": {
                    "type": "string"
                },
                "updatedAt": {
                    "type": "string"
                },
                "barcode": {
                    "type": "string"
                },
                "qrCode": {
                    "type": "string"
                }
            }
        }
    }
}