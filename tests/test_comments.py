import pytest

class TestCommentsAPI:
    
    def test_get_comments_for_post(self, api_client):
        """Тест: получение комментариев для поста"""
        post_id = 1
        response = api_client.get(f"posts/{post_id}/comments")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        for comment in data:
            assert comment["postId"] == post_id
    
    def test_get_comment_by_id(self, api_client):
        """Тест: получение комментария по ID"""
        comment_id = 1
        response = api_client.get(f"comments/{comment_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == comment_id
        assert "name" in data
        assert "email" in data
        assert "body" in data
