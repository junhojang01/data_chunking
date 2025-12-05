"""
통합 처리 엔드포인트 테스트
"""
import io
from pathlib import Path


def test_process_endpoint_with_pdf(client):
    """PDF 파일 처리 테스트"""
    # 더미 PDF 파일 생성
    pdf_content = b"%PDF-1.4\n%dummy pdf content"
    files = {"file": ("test.pdf", io.BytesIO(pdf_content), "application/pdf")}
    
    # TODO: 실제 PDF 처리 로직 구현 후 활성화
    # response = client.post("/api/v1/process", files=files)
    # assert response.status_code == 200
    # data = response.json()
    # assert data["success"] is True
    # assert "data" in data


def test_process_endpoint_with_invalid_file(client):
    """잘못된 파일 형식 테스트"""
    invalid_content = b"invalid content"
    files = {"file": ("test.exe", io.BytesIO(invalid_content), "application/x-msdownload")}
    
    response = client.post("/api/v1/process", files=files)
    assert response.status_code == 400  # Bad Request


def test_process_endpoint_with_custom_chunk_size(client):
    """커스텀 청크 설정 테스트"""
    pdf_content = b"%PDF-1.4\n%dummy pdf content"
    files = {"file": ("test.pdf", io.BytesIO(pdf_content), "application/pdf")}
    data = {"chunk_size": 1500, "chunk_overlap": 300}
    
    # TODO: 실제 PDF 처리 로직 구현 후 활성화
    # response = client.post("/api/v1/process", files=files, data=data)
    # assert response.status_code == 200

