from app import app


def test_create_and_get():
    client = app.test_client()
    created = client.post("/tasks", json={"title": "Write tests"})
    assert created.status_code == 201
    task_id = created.get_json()["id"]
    assert client.get(f"/tasks/{task_id}").get_json()["title"] == "Write tests"


def test_blank_title_rejected():
    assert app.test_client().post("/tasks", json={"title": "  "}).status_code == 400
