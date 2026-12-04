import json
import requests
from utils.logger import get_logger

logger = get_logger("test_posts")
BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_by_id():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    logger.info("Test GET /posts/1 aprobado")


def test_create_post():
    with open("data/api_payloads.json", encoding="utf-8") as f:
        payload = json.load(f)["new_post"]

    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    logger.info("Test POST /posts aprobado")


def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code in (200, 204)
    logger.info("Test DELETE /posts/1 aprobado")


def test_get_post_not_found():
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=10)
    assert response.status_code == 404
    logger.info("Test GET /posts/999999 (404) aprobado")
