"""
청킹 서비스
"""
from pathlib import Path
from app.config import Settings
from app.core.chunker import TextChunker
from app.core.parser import DataParser
from app.services.pdf_service import PDFService
from typing import Dict, Any, List


class ChunkService:
    """청킹 관련 서비스"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.chunker = TextChunker()
        self.parser = DataParser()
        self.pdf_service = PDFService(settings)
    
    async def chunk_text(
        self,
        text: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> List[Dict[str, Any]]:
        """텍스트 청킹"""
        print(f"\n✂️  청킹 시작: 텍스트 길이 {len(text)}자, 청크 크기 {chunk_size}, 오버랩 {chunk_overlap}")
        chunks = await self.chunker.chunk_text(text, chunk_size, chunk_overlap)
        print(f"청킹 완료: {chunks}")
        return chunks
    
    async def process_document(
        self,
        pdf_path: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> Dict[str, Any]:
        """
        PDF 문서 전체 처리 파이프라인
        
        1. PDF에서 텍스트/이미지 추출
        2. 텍스트 청킹
        3. JSON으로 파싱
        4. 결과 저장
        """
        print(f"\n🔄 문서 처리 시작: {pdf_path}")
        
        # 1. 추출
        print("\n📝 1단계: 텍스트/이미지 추출")
        extracted = await self.pdf_service.extract_all(pdf_path)
        text = extracted["text"]
        images = extracted["images"]
        print(f"   - 텍스트: {len(text)}자")
        print(f"   - 이미지: {len(images)}개")
        
        # 2. 청킹
        print(f"\n✂️  2단계: 청킹 (크기: {chunk_size}, 오버랩: {chunk_overlap})")
        chunks = await self.chunker.chunk_text(text, chunk_size, chunk_overlap)
        print(f"   - 생성된 청크: {len(chunks)}개")
        
        # 3. JSON 파싱 및 저장
        print("\n💾 3단계: JSON 파싱 및 저장")
        pdf_name = Path(pdf_path).stem
        output_path = self.settings.OUTPUT_DIR / f"{pdf_name}_processed.json"
        
        result = await self.parser.parse_document_result(
            text=text,
            images=images,
            chunks=chunks,
            output_path=str(output_path),
        )
        
        result["output_path"] = str(output_path)
        print(f"   - 저장 경로: {output_path}")
        print("\n✅ 문서 처리 완료!")
        
        return result

