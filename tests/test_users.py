class TestUsersAPI:
    
    def test_get_all_users(self, api_client):
        """Тест: получение всех пользователей"""
        response = api_client.get("users")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 10  # JSONPlaceholder имеет 10 пользователей
    
    def test_get_user_by_id(self, api_client):
        """Тест: получение пользователя по ID"""
        user_id = 1
        response = api_client.get(f"users/{user_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert "name" in data
        assert "email" in data
        assert "address" in data
        assert "company" in data
    
    def test_get_user_posts(self, api_client):
        """Тест: получение постов пользователя"""
        user_id = 1
        response = api_client.get(f"users/{user_id}/posts")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for post in data:
            assert post["userId"] == user_id
