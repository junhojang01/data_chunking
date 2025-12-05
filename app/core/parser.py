"""
JSON 파싱 및 데이터 구조화 로직
"""
import json
from typing import Dict, Any, List
from pathlib import Path


class DataParser:
    """데이터 파싱 클래스"""
    
    @staticmethod
    async def parse_chunks_to_json(
        chunks: List[Dict[str, Any]],
        output_path: str = None,
    ) -> Dict[str, Any]:
        """
        청크를 JSON 구조로 파싱
        
        원하는 데이터 구조로 변환
        """
        parsed_data = {
            "document": {
                "total_chunks": len(chunks),
                "chunks": chunks,
            },
            "metadata": {
                "version": "1.0",
                "format": "chunked_document",
            }
        }
        
        # 파일로 저장 (옵션)
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(parsed_data, f, ensure_ascii=False, indent=2)
        
        return parsed_data
    
    @staticmethod
    async def parse_document_result(
        text: str,
        images: List[str],
        chunks: List[Dict[str, Any]],
        output_path: str = None,
    ) -> Dict[str, Any]:
        """전체 문서 처리 결과를 구조화된 JSON으로 파싱"""
        parsed_data = {
            "document": {
                "content": {
                    "text": text,
                    "text_length": len(text),
                },
                "images": {
                    "paths": images,
                    "count": len(images),
                },
                "chunks": {
                    "items": chunks,
                    "total": len(chunks),
                }
            },
            "metadata": {
                "version": "1.0",
                "format": "full_document",
            }
        }
        
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(parsed_data, f, ensure_ascii=False, indent=2)
        
        return parsed_data

