def test_get_username(mocker):
    mocker.patch(
        "service.fetch_user",
        return_value={"id": 2, "name": "Bob"}
    )

    from service import get_username
    assert get_username() == "Bob"
