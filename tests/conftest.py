"""
Pytest 설정 및 공통 픽스처
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import get_settings


@pytest.fixture
def client():
    """테스트 클라이언트"""
    return TestClient(app)


@pytest.fixture
def settings():
    """설정 픽스처"""
    return get_settings()

