"""
PDF 텍스트/이미지 추출 로직
"""
from pathlib import Path
from typing import List, Dict, Any
import pdfplumber


class PDFExtractor:
    """PDF 추출 클래스"""
    
    @staticmethod
    async def extract_text(pdf_path: str) -> str:
        """
        PDF에서 텍스트 추출 (pdfplumber 사용)
        """
        pdf_path = Path(pdf_path)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF 파일을 찾을 수 없습니다: {pdf_path}")
        
        try:
            text_content = ""
            
            with pdfplumber.open(pdf_path) as pdf:
                print(f"📄 PDF 페이지 수: {len(pdf.pages)}")
                
                for page_num, page in enumerate(pdf.pages, start=1):
                    page_text = page.extract_text()
                    
                    if page_text:
                        text_content += f"\n--- 페이지 {page_num} ---\n"
                        text_content += page_text
                        text_content += "\n"
                
            if not text_content.strip():
                return "[경고] PDF에서 텍스트를 추출할 수 없습니다. 이미지 기반 PDF일 수 있습니다."
            
            print(f"✅ 텍스트 추출 완료: {len(text_content)} 문자")
            return text_content.strip()
            
        except Exception as e:
            raise Exception(f"PDF 텍스트 추출 실패: {str(e)}")
    
    @staticmethod
    async def extract_images(pdf_path: str, output_dir: str) -> List[str]:
        """
        PDF에서 의미있는 이미지만 추출 (PyMuPDF 사용)
        
        필터링 기준:
        - 최소 크기: 100x100 픽셀
        - 최소 파일 크기: 10KB
        - 너무 작은 로고/아이콘 제외
        """
        pdf_path = Path(pdf_path)
        output_dir = Path(output_dir)
        
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF 파일을 찾을 수 없습니다: {pdf_path}")
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        try:
            import fitz  # PyMuPDF
            from PIL import Image
            import io
            
            pdf_document = fitz.open(pdf_path)
            image_paths = []
            total_images = 0
            filtered_count = 0
            
            print(f"🖼️  이미지 추출 시작: {len(pdf_document)} 페이지")
            
            for page_num in range(len(pdf_document)):
                page = pdf_document[page_num]
                images = page.get_images()
                
                for img_index, img in enumerate(images):
                    total_images += 1
                    
                    try:
                        xref = img[0]
                        base_image = pdf_document.extract_image(xref)
                        image_bytes = base_image["image"]
                        image_ext = base_image["ext"]
                        
                        # 이미지 정보 확인
                        img_pil = Image.open(io.BytesIO(image_bytes))
                        width, height = img_pil.size
                        file_size = len(image_bytes)
                        
                        # 필터링 조건
                        MIN_WIDTH = 100
                        MIN_HEIGHT = 100
                        MIN_FILE_SIZE = 10 * 1024  # 10KB
                        MAX_FILE_SIZE = 20 * 1024 * 1024  # 20MB
                        
                        # 너무 작거나 큰 이미지 제외
                        if width < MIN_WIDTH or height < MIN_HEIGHT:
                            print(f"   ⏭️  건너뜀: 페이지 {page_num+1} 이미지 {img_index+1} - 너무 작음 ({width}x{height})")
                            filtered_count += 1
                            continue
                        
                        if file_size < MIN_FILE_SIZE:
                            print(f"   ⏭️  건너뜀: 페이지 {page_num+1} 이미지 {img_index+1} - 파일 크기 작음 ({file_size/1024:.1f}KB)")
                            filtered_count += 1
                            continue
                        
                        if file_size > MAX_FILE_SIZE:
                            print(f"   ⏭️  건너뜀: 페이지 {page_num+1} 이미지 {img_index+1} - 파일 너무 큼 ({file_size/1024/1024:.1f}MB)")
                            filtered_count += 1
                            continue
                        
                        # 단색 이미지 체크 (로고나 아이콘일 가능성)
                        if PDFExtractor._is_solid_color_image(img_pil):
                            print(f"   ⏭️  건너뜀: 페이지 {page_num+1} 이미지 {img_index+1} - 단색 이미지")
                            filtered_count += 1
                            continue
                        
                        # 의미있는 이미지로 판단 → 저장
                        image_path = output_dir / f"page{page_num+1}_img{img_index+1}.{image_ext}"
                        
                        with open(image_path, "wb") as f:
                            f.write(image_bytes)
                        
                        image_paths.append(str(image_path))
                        print(f"   ✅ 저장: 페이지 {page_num+1} 이미지 {img_index+1} - {width}x{height}, {file_size/1024:.1f}KB")
                        
                    except Exception as e:
                        print(f"   ⚠️  페이지 {page_num+1} 이미지 {img_index+1} 처리 실패: {e}")
                        continue
            
            pdf_document.close()
            print(f"\n📊 이미지 추출 결과:")
            print(f"   - 전체 이미지: {total_images}개")
            print(f"   - 필터링됨: {filtered_count}개")
            print(f"   - 저장됨: {len(image_paths)}개")
            
            return image_paths
            
        except ImportError:
            print("⚠️  PyMuPDF (fitz)가 설치되지 않았습니다. 이미지 추출을 건너뜁니다.")
            return []
        except Exception as e:
            raise Exception(f"PDF 이미지 추출 실패: {str(e)}")
    
    @staticmethod
    def _is_solid_color_image(img: 'Image.Image', threshold: int = 10) -> bool:
        """
        이미지가 거의 단색인지 확인 (로고/아이콘 필터링용)
        
        Args:
            img: PIL Image 객체
            threshold: 색상 변화가 이 값보다 작으면 단색으로 판단
        
        Returns:
            True면 단색 이미지 (필터링 대상)
        """
        try:
            # 이미지를 작게 리사이즈해서 빠르게 분석
            small_img = img.resize((50, 50))
            colors = small_img.getcolors(maxcolors=256)
            
            if colors is None:
                # 색상이 너무 많으면 의미있는 이미지
                return False
            
            # 색상 종류가 너무 적으면 단색 이미지
            if len(colors) < threshold:
                return True
            
            return False
            
        except Exception:
            # 분석 실패 시 안전하게 False (저장)
            return False
    
    @staticmethod
    async def extract_all(pdf_path: str, output_dir: str) -> Dict[str, Any]:
        """텍스트와 이미지 모두 추출"""
        text = await PDFExtractor.extract_text(pdf_path)
        images = await PDFExtractor.extract_images(pdf_path, output_dir)
        
        return {
            "text": text,
            "images": images,
            "text_length": len(text),
            "image_count": len(images),
        }

