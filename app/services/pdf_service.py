"""
PDF 처리 서비스
"""
from pathlib import Path
from app.config import Settings
from app.core.converter import FileConverter
from app.core.extractor import PDFExtractor
from typing import Dict, Any, List


class PDFService:
    """PDF 관련 서비스"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.converter = FileConverter()
        self.extractor = PDFExtractor()
    
    async def convert_to_pdf(self, file_path: str) -> str:
        """파일을 PDF로 변환하고 PDF 경로 반환"""
        pdf_path = await self.converter.convert_to_pdf(file_path)
        return pdf_path
    
    async def extract_text(self, pdf_path: str) -> str:
        """PDF에서 텍스트 추출"""
        return await self.extractor.extract_text(pdf_path)
    
    async def extract_images(self, pdf_path: str) -> List[str]:
        """PDF에서 이미지 추출"""
        pdf_name = Path(pdf_path).stem
        output_dir = self.settings.EXTRACTED_DIR / pdf_name
        
        return await self.extractor.extract_images(pdf_path, str(output_dir))
    
    async def extract_all(self, pdf_path: str) -> Dict[str, Any]:
        """PDF에서 텍스트와 이미지 모두 추출"""
        pdf_name = Path(pdf_path).stem
        output_dir = self.settings.EXTRACTED_DIR / pdf_name
        
        return await self.extractor.extract_all(pdf_path, str(output_dir))

