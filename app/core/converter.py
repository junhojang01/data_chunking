"""
파일 형식 변환 로직
"""
from pathlib import Path
from typing import Optional


class FileConverter:
    """파일 형식 변환 클래스"""
    
    @staticmethod
    async def convert_to_pdf(file_path: str) -> str:
        """
        파일을 PDF로 변환
        
        TODO: 
        - DOCX → PDF: python-docx, docx2pdf
        - PPTX → PDF: python-pptx
        - XLSX → PDF: openpyxl + reportlab
        - 이미지 → PDF: Pillow + reportlab
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {file_path}")
        
        extension = file_path.suffix.lower()
        
        if extension == ".pdf":
            return str(file_path)
        
        # TODO: 실제 변환 로직 구현
        raise NotImplementedError(f"{extension} 형식은 아직 지원되지 않습니다")

