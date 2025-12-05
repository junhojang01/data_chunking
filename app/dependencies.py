"""
FastAPI 의존성 주입
"""
from fastapi import Depends
from app.config import Settings, get_settings


def get_app_settings() -> Settings:
    """앱 설정 의존성"""
    return get_settings()

