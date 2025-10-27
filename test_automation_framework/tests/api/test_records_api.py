import pytest

@pytest.mark.api
def test_create_and_get_record(api_auth):
    payload = {"title": "Test Note", "content": "Hello"}
    create = api_auth.client.post("/records", json=payload)
    assert create.status_code == 201
    rec_id = create.json()["id"]

    get = api_auth.client.get(f"/records/{rec_id}")
    assert get.status_code == 200
    data = get.json()
    assert data["title"] == "Test Note"
