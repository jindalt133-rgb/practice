from jsonschema import validate

schema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"}
    },
    "required": ["id", "name"]
}

data = {
    "id": 1,
    "name": "Tisha"
}

validate(instance=data, schema=schema)  # ✔ passes