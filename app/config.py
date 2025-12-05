"""
애플리케이션 설정 관리
"""
from pydantic_settings import BaseSettings
from functools import lru_cache
from pathlib import Path


class Settings(BaseSettings):
    """애플리케이션 설정"""
    
    # 앱 기본 설정
    APP_NAME: str = "Data Chunking Service"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    # API 설정
    API_V1_PREFIX: str = "/api/v1"
    
    # 파일 업로드 설정
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: list[str] = [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"]
    
    # 저장소 경로
    BASE_DIR: Path = Path(__file__).parent.parent
    UPLOAD_DIR: Path = BASE_DIR / "storage" / "uploads"
    CONVERTED_DIR: Path = BASE_DIR / "storage" / "converted"
    EXTRACTED_DIR: Path = BASE_DIR / "storage" / "extracted"
    OUTPUT_DIR: Path = BASE_DIR / "storage" / "output"
    LOG_DIR: Path = BASE_DIR / "logs"
    
    # 청킹 설정
    CHUNK_SIZE: int = 1000  # 토큰 수
    CHUNK_OVERLAP: int = 200  # 겹치는 토큰 수
    
    # 데이터베이스 설정 (필요시)
    DATABASE_URL: str = "sqlite:///./data_chunking.db"
    
    # CORS 설정
    CORS_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

    def create_directories(self):
        """필요한 디렉토리 생성"""
        for directory in [
            self.UPLOAD_DIR,
            self.CONVERTED_DIR,
            self.EXTRACTED_DIR,
            self.OUTPUT_DIR,
            self.LOG_DIR,
        ]:
            directory.mkdir(parents=True, exist_ok=True)


@lru_cache()
def get_settings() -> Settings:
    """설정 싱글톤 인스턴스 반환"""
    settings = Settings()
    settings.create_directories()
    return settings

