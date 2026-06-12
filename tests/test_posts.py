import pytest
import json
import jsonschema
from jsonschema import validate

# JSON схема для поста
post_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "integer"}
    },
    "required": ["id", "title", "body", "userId"]
}

class TestPostsAPI:
    
    def test_get_all_posts(self, api_client):
        """Тест: получение всех постов"""
        response = api_client.get("posts")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        # Проверяем структуру первого поста
        validate(instance=data[0], schema=post_schema)
    
    def test_get_post_by_id(self, api_client):
        """Тест: получение поста по ID"""
        post_id = 1
        response = api_client.get(f"posts/{post_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == post_id
        assert "title" in data
        assert "body" in data
        validate(instance=data, schema=post_schema)
    
    def test_create_post(self, api_client, sample_post):
        """Тест: создание нового поста"""
        response = api_client.post("posts", sample_post)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == sample_post["title"]
        assert data["body"] == sample_post["body"]
        assert data["userId"] == sample_post["userId"]
        assert "id" in data
    
    def test_update_post(self, api_client):
        """Тест: обновление поста"""
        updated_data = {
            "id": 1,
            "title": "Updated Title",
            "body": "Updated Body",
            "userId": 1
        }
        response = api_client.put("posts/1", updated_data)
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["body"] == "Updated Body"
    
    def test_delete_post(self, api_client):
        """Тест: удаление поста"""
        response = api_client.delete("posts/1")
        assert response.status_code == 200
    
    def test_get_nonexistent_post(self, api_client):
        """Тест: получение несуществующего поста"""
        response = api_client.get("posts/99999")
        assert response.status_code == 404
        # JSONPlaceholder возвращает пустой объект для несуществующего поста
        data = response.json()
        assert isinstance(data, dict)
    
    def test_create_post_without_title(self, api_client):
        """Негативный тест: создание поста без заголовка"""
        invalid_post = {
            "body": "Body without title",
            "userId": 1
        }
        response = api_client.post("posts", invalid_post)
        # API может вернуть 201 или 400, проверяем что нет ошибки сервера
        assert response.status_code < 500
