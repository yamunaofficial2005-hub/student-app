from app import app

def test_add_and_delete(tmp_path):
    app.config["DB_PATH"] = str(tmp_path / "test.db")
    client = app.test_client()

    client.post("/add", data={"name": "Kumar"})
    assert b"Kumar" in client.get("/").data

    client.post("/delete/1")
    assert b"Kumar" not in client.get("/").data
