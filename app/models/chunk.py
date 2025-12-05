"""
청킹 관련 Pydantic 모델
"""
from pydantic import BaseModel, Field
from typing import Optional, List


class ChunkRequest(BaseModel):
    """청킹 요청"""
    text: str = Field(..., description="청킹할 텍스트")
    chunk_size: Optional[int] = Field(None, description="청크 크기 (토큰 수)")
    chunk_overlap: Optional[int] = Field(None, description="청크 오버랩 (토큰 수)")


class ChunkItem(BaseModel):
    """개별 청크"""
    index: int = Field(..., description="청크 인덱스")
    content: str = Field(..., description="청크 내용")
    start_char: int = Field(..., description="시작 문자 위치")
    end_char: int = Field(..., description="끝 문자 위치")
    token_count: int = Field(..., description="토큰 수")


class ChunkResponse(BaseModel):
    """청킹 응답"""
    chunks: List[ChunkItem] = Field(..., description="청크 리스트")
    total_chunks: int = Field(..., description="총 청크 수")
    original_length: int = Field(..., description="원본 텍스트 길이")

