"""
파일 관련 유틸리티
"""
from pathlib import Path
from typing import List
import mimetypes


def get_mime_type(file_path: str) -> str:
    """파일의 MIME 타입 반환"""
    mime_type, _ = mimetypes.guess_type(file_path)
    return mime_type or "application/octet-stream"


def ensure_directory(path: str | Path) -> Path:
    """디렉토리 존재 확인 및 생성"""
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def list_files(directory: str | Path, pattern: str = "*") -> List[Path]:
    """디렉토리 내 파일 목록 반환"""
    directory = Path(directory)
    if not directory.exists():
        return []
    return list(directory.glob(pattern))


def get_file_size_mb(file_path: str | Path) -> float:
    """파일 크기를 MB 단위로 반환"""
    path = Path(file_path)
    if not path.exists():
        return 0.0
    return path.stat().st_size / (1024 * 1024)

