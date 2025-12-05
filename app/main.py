"""
FastAPI 메인 애플리케이션
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import get_settings
from app.api.v1.router import api_router
from app.exceptions.handlers import setup_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """애플리케이션 시작/종료 이벤트"""
    settings = get_settings()
    settings.create_directories()
    print(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} 시작됨")
    yield
    print("👋 애플리케이션 종료")


# FastAPI 앱 생성
app = FastAPI(
    title="Data Chunking API",
    description="비정형 데이터를 PDF로 변환하고 청킹하여 JSON으로 파싱하는 서비스",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS 설정
settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 예외 핸들러 설정
setup_exception_handlers(app)

# API 라우터 등록
app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/")
async def root():
    """Health check 엔드포인트"""
    return {
        "message": "Data Chunking API",
        "version": settings.APP_VERSION,
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """상태 확인 엔드포인트"""
    return {"status": "healthy"}

