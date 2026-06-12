import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture
def api_client():
    """Фикстура для HTTP клиента"""
    class ApiClient:
        def __init__(self, base_url):
            self.base_url = base_url
        
        def get(self, endpoint, params=None):
            return requests.get(f"{self.base_url}/{endpoint}", params=params)
        
        def post(self, endpoint, data=None):
            return requests.post(f"{self.base_url}/{endpoint}", json=data)
        
        def put(self, endpoint, data=None):
            return requests.put(f"{self.base_url}/{endpoint}", json=data)
        
        def delete(self, endpoint):
            return requests.delete(f"{self.base_url}/{endpoint}")
    
    return ApiClient(BASE_URL)

@pytest.fixture
def sample_post():
    """Пример поста для тестов"""
    return {
        "title": "Test Post",
        "body": "This is a test post body",
        "userId": 1
    }
