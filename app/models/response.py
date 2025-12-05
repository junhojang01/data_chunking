"""
공통 응답 모델
"""
from pydantic import BaseModel
from typing import Any, Optional


class SuccessResponse(BaseModel):
    """성공 응답 모델"""
    success: bool = True
    message: str
    data: Optional[Any] = None


class ErrorResponse(BaseModel):
    """에러 응답 모델"""
    success: bool = False
    error: str
    detail: Optional[str] = None

