"""
파일 처리 서비스
"""
from pathlib import Path
from fastapi import UploadFile
from app.config import Settings
import uuid
from datetime import datetime


class FileService:
    """파일 관리 서비스"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
    
    async def save_upload(self, file: UploadFile, content: bytes) -> Path:
        """업로드된 파일 저장"""
        # 고유한 파일명 생성 (타임스탬프 + UUID)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        file_extension = Path(file.filename).suffix
        
        new_filename = f"{timestamp}_{unique_id}{file_extension}"
        save_path = self.settings.UPLOAD_DIR / new_filename
        
        # 파일 저장
        with open(save_path, "wb") as f:
            f.write(content)
        
        return save_path
    
    async def get_file_info(self, file_path: str) -> dict:
        """파일 정보 조회"""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {file_path}")
        
        return {
            "filename": path.name,
            "size": path.stat().st_size,
            "extension": path.suffix,
            "created": datetime.fromtimestamp(path.stat().st_ctime).isoformat(),
            "modified": datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
        }

