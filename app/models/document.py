"""
문서 관련 Pydantic 모델
"""
from pydantic import BaseModel, Field
from typing import Optional


class ConvertRequest(BaseModel):
    """PDF 변환 요청"""
    file_path: str = Field(..., description="변환할 파일 경로")


class ConvertResponse(BaseModel):
    """PDF 변환 응답"""
    pdf_path: str = Field(..., description="생성된 PDF 경로")
    original_path: str = Field(..., description="원본 파일 경로")
    pages: int = Field(..., description="PDF 페이지 수")


class ExtractRequest(BaseModel):
    """추출 요청"""
    pdf_path: str = Field(..., description="추출할 PDF 경로")

