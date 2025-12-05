"""
통합 문서 처리 엔드포인트
파일 업로드 → PDF 변환 → 텍스트/이미지 추출 → 청킹 → JSON 파싱
"""
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, Form
from typing import Optional
from app.config import Settings, get_settings
from app.services.file_service import FileService
from app.services.pdf_service import PDFService
from app.services.chunk_service import ChunkService
from app.models.response import SuccessResponse
from app.utils.validation import validate_file_extension, validate_file_size

router = APIRouter(prefix="/process", tags=["Process"])


@router.post("", response_model=SuccessResponse)
async def process_document(
    file: UploadFile = File(..., description="처리할 문서 파일"),
    chunk_size: Optional[int] = Form(None, description="청크 크기 (토큰 수)"),
    chunk_overlap: Optional[int] = Form(None, description="청크 오버랩 (토큰 수)"),
    settings: Settings = Depends(get_settings),
):
    """
    문서 전체 처리 파이프라인
    
    **단일 엔드포인트로 모든 처리를 수행합니다:**
    
    1. 📤 파일 업로드 및 저장
    2. 🔄 PDF 변환 (필요시)
    3. 📝 텍스트 추출
    4. 🖼️ 이미지 추출
    5. ✂️ 텍스트 청킹
    6. 💾 JSON으로 파싱 및 저장
    
    **지원 형식:**
    - PDF (직접 처리)
    - DOCX, DOC (→ PDF 변환)
    - PPTX (→ PDF 변환)
    - XLSX (→ PDF 변환)
    - TXT (→ PDF 변환)
    
    **반환 데이터:**
    - 추출된 텍스트
    - 추출된 이미지 경로 목록
    - 청크 데이터
    - 저장된 JSON 파일 경로
    """
    try:
        # 1. 파일 검증
        validate_file_extension(file.filename, settings.ALLOWED_EXTENSIONS)
        
        content = await file.read()
        validate_file_size(content, settings.MAX_UPLOAD_SIZE)
        await file.seek(0)
        
        # 2. 파일 저장
        file_service = FileService(settings)
        saved_path = await file_service.save_upload(file, content)
        
        print(f"📤 파일 업로드 완료: {saved_path}")
        
        # 3. PDF 변환 (필요시)
        pdf_service = PDFService(settings)
        pdf_path = await pdf_service.convert_to_pdf(str(saved_path))
        
        print(f"🔄 PDF 변환 완료: {pdf_path}")
        
        # 4. 텍스트/이미지 추출 + 청킹 + JSON 파싱
        chunk_service = ChunkService(settings)
        result = await chunk_service.process_document(
            pdf_path=pdf_path,
            chunk_size=chunk_size or settings.CHUNK_SIZE,
            chunk_overlap=chunk_overlap or settings.CHUNK_OVERLAP,
        )
        
        print(f"✅ 처리 완료: {result.get('output_path')}")
        
        # 5. 응답 데이터 구성
        return SuccessResponse(
            message="문서 처리 완료",
            data={
                "original_file": {
                    "filename": file.filename,
                    "size": len(content),
                    "saved_path": str(saved_path),
                },
                "pdf_path": pdf_path,
                "processing_result": {
                    "text_length": result["document"]["content"]["text_length"],
                    "image_count": result["document"]["images"]["count"],
                    "chunk_count": result["document"]["chunks"]["total"],
                },
                "output": {
                    "json_path": result.get("output_path"),
                    "data": result,
                },
                "settings": {
                    "chunk_size": chunk_size or settings.CHUNK_SIZE,
                    "chunk_overlap": chunk_overlap or settings.CHUNK_OVERLAP,
                }
            }
        )
        
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=f"파일을 찾을 수 없습니다: {str(e)}")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"잘못된 요청: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"처리 실패: {str(e)}")


@router.get("/status/{task_id}", response_model=SuccessResponse)
async def get_processing_status(task_id: str):
    """
    처리 상태 확인 (향후 비동기 처리용)
    
    TODO: Celery나 RQ로 백그라운드 작업 구현 시 사용
    """
    return SuccessResponse(
        message="작업 상태 조회",
        data={
            "task_id": task_id,
            "status": "completed",
            "progress": 100,
        }
    )

