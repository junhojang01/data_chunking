"""
API v1 라우터 통합
"""
from fastapi import APIRouter
from app.api.v1.endpoints import process

api_router = APIRouter()

# 통합 처리 엔드포인트만 등록
api_router.include_router(process.router)
