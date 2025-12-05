# Data Chunking Service

비정형 데이터(파일)를 PDF로 변환하고, 텍스트/이미지를 추출하여 청킹한 후 JSON으로 파싱하는 FastAPI 기반 서비스입니다.

## 🎯 주요 기능

- 📤 **파일 업로드**: PDF, DOCX, PPTX, XLSX 등 다양한 형식 지원
- 🔄 **PDF 변환**: 비정형 문서를 PDF로 자동 변환
- 📝 **텍스트 추출**: PDF에서 텍스트 추출
- 🖼️ **이미지 추출**: PDF 내 이미지 추출 및 저장
- ✂️ **텍스트 청킹**: 긴 텍스트를 의미있는 단위로 분할
- 📊 **JSON 파싱**: 구조화된 JSON 형식으로 데이터 변환

## 📁 프로젝트 구조

```
data_chunking/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/
│   │   │   └── process.py    # 통합 처리 엔드포인트 (올인원)
│   │   └── router.py         # 라우터 통합
│   ├── core/                 # 핵심 비즈니스 로직
│   │   ├── converter.py      # PDF 변환
│   │   ├── extractor.py      # 텍스트/이미지 추출
│   │   ├── chunker.py        # 청킹
│   │   └── parser.py         # JSON 파싱
│   ├── services/             # 서비스 레이어
│   │   ├── file_service.py   # 파일 관리
│   │   ├── pdf_service.py    # PDF 처리
│   │   └── chunk_service.py  # 청킹 및 통합 처리
│   ├── models/               # Pydantic 모델
│   ├── utils/                # 유틸리티
│   ├── exceptions/           # 예외 처리
│   ├── config.py             # 설정
│   └── main.py               # FastAPI 앱
├── storage/                  # 파일 저장소
│   ├── uploads/              # 업로드된 파일
│   ├── converted/            # 변환된 PDF
│   ├── extracted/            # 추출된 텍스트/이미지
│   └── output/               # 최종 JSON 출력
├── logs/                     # 로그 파일
├── tests/                    # 테스트
├── requirements.txt          # 패키지 의존성
└── README.md
```

## 🎯 워크플로우

```
파일 업로드 (POST /api/v1/process)
    ↓
📤 파일 저장 (storage/uploads/)
    ↓
🔄 PDF 변환 (필요시, storage/converted/)
    ↓
📝 텍스트 추출
    ↓
🖼️ 이미지 추출 (storage/extracted/)
    ↓
✂️ 텍스트 청킹
    ↓
💾 JSON 파싱 및 저장 (storage/output/)
    ↓
✅ 결과 반환
```

## 🚀 시작하기

### 1. 가상환경 생성 및 활성화

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate  # Windows
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경변수 설정

```bash
cp .env.example .env
# .env 파일을 열어 필요한 설정 수정
```

### 4. 서버 실행

```bash
# 개발 모드 (hot reload)
uvicorn app.main:app --reload

# 프로덕션 모드
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

서버가 실행되면 http://localhost:8000 에서 접속 가능합니다.

## 📖 API 문서

서버 실행 후 다음 URL에서 자동 생성된 API 문서를 확인할 수 있습니다:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 API 엔드포인트

### 문서 처리 (올인원)
```bash
POST /api/v1/process
```

**단일 엔드포인트로 모든 처리 수행:**
- 파일 업로드
- PDF 변환 (필요시)
- 텍스트/이미지 추출
- 청킹
- JSON 파싱 및 저장

### 처리 상태 확인 (향후 비동기 처리용)
```bash
GET /api/v1/process/status/{task_id}
```

## 💡 사용 예제

### 문서 처리 (All-in-One)

```bash
# 기본 처리 (기본 청크 설정 사용)
curl -X POST "http://localhost:8000/api/v1/process" \
  -F "file=@document.pdf"

# 커스텀 청크 설정
curl -X POST "http://localhost:8000/api/v1/process" \
  -F "file=@document.docx" \
  -F "chunk_size=1500" \
  -F "chunk_overlap=300"

# Python 예제
import requests

with open("document.pdf", "rb") as f:
    files = {"file": f}
    data = {
        "chunk_size": 1000,
        "chunk_overlap": 200
    }
    response = requests.post(
        "http://localhost:8000/api/v1/process",
        files=files,
        data=data
    )
    result = response.json()
    print(result)
```

## 🛠️ 개발 가이드

### 코드 스타일

```bash
# Black 포매팅
black app/

# Flake8 린팅
flake8 app/
```

### 테스트 실행

```bash
pytest
pytest --cov=app  # 커버리지 포함
```

## 📝 TODO

- [ ] PDF 변환 로직 구현 (DOCX, PPTX, XLSX → PDF)
- [ ] 실제 PDF 텍스트 추출 구현 (pdfplumber)
- [ ] 실제 이미지 추출 구현 (PyMuPDF)
- [ ] LangChain 기반 스마트 청킹 구현
- [ ] 데이터베이스 연동 (선택)
- [ ] 비동기 작업 큐 (Celery/RQ)
- [ ] 사용자 인증 및 권한 관리
- [ ] 로깅 시스템 개선
- [ ] 단위 테스트 및 통합 테스트 작성
- [ ] Docker 컨테이너화
- [ ] CI/CD 파이프라인 구축

## 🤝 기여하기

이슈와 PR은 언제나 환영합니다!

## 📄 라이선스

MIT License

