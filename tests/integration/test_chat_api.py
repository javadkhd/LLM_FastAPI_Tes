def test_chat_endpoint_success(client):
    response = client.post(
        "/chat",
        json={"message": "Hello"}
    )

    assert response.status_code == 200
    data = response.json()

    assert "response" in data
    assert "session_id" in data


def test_chat_with_session(client):
    r1 = client.post("/chat", json={"message": "Hi"})
    session_id = r1.json()["session_id"]

    r2 = client.post(
        "/chat",
        json={
            "message": "Next",
            "session_id": session_id
        }
    )

    assert r2.json()["session_id"] == session_id


def test_chat_missing_message(client):
    response = client.post("/chat", json={})
    assert response.status_code == 422
