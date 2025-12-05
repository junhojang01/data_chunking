"""
검증 유틸리티
"""
from pathlib import Path
from fastapi import HTTPException


def validate_file_extension(filename: str, allowed_extensions: list[str]) -> None:
    """파일 확장자 검증"""
    file_ext = Path(filename).suffix.lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"지원하지 않는 파일 형식입니다. 허용된 형식: {', '.join(allowed_extensions)}"
        )


def validate_file_size(content: bytes, max_size: int) -> None:
    """파일 크기 검증"""
    if len(content) > max_size:
        max_mb = max_size / (1024 * 1024)
        raise HTTPException(
            status_code=400,
            detail=f"파일 크기가 너무 큽니다. 최대 {max_mb}MB까지 업로드 가능합니다."
        )

