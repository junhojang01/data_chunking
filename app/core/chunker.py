"""
텍스트 청킹 로직
"""
from typing import List, Dict, Any


class TextChunker:
    """텍스트 청킹 클래스"""
    
    @staticmethod
    async def chunk_text(
        text: str,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ) -> List[Dict[str, Any]]:
        """
        텍스트를 청크로 분할 (LangChain 사용)
        """
        if not text:
            return []
        
        try:
            from langchain_text_splitters import RecursiveCharacterTextSplitter
            
            # LangChain의 RecursiveCharacterTextSplitter 사용
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
                length_function=len,
                separators=["\n\n", "\n", " ", ""],  # 단락, 줄, 단어, 문자 순으로 분할
            )
            
            splits = text_splitter.split_text(text)
            
            chunks = []
            current_pos = 0
            
            for index, split_text in enumerate(splits):
                # 원본 텍스트에서 청크의 위치 찾기
                start_char = text.find(split_text, current_pos)
                if start_char == -1:
                    start_char = current_pos
                end_char = start_char + len(split_text)
                
                chunk_data = {
                    "index": index,
                    "content": split_text,
                    "start_char": start_char,
                    "end_char": end_char,
                    "token_count": len(split_text.split()),
                    "char_count": len(split_text),
                }
                
                chunks.append(chunk_data)
                
                # 디버그 출력 (일부만)
                preview = split_text[:100] + "..." if len(split_text) > 100 else split_text
                print(f"✂️  청크 {index}: {len(split_text)}자, {chunk_data['token_count']}단어 - {split_text}")
                
                current_pos = end_char
            
            print(f"✅ 청킹 완료: 총 {len(chunks)}개 청크 생성")
            return chunks
            
        except ImportError:
            print("⚠️  LangChain이 설치되지 않아 간단한 청킹을 사용합니다.")
            # 폴백: 간단한 구현
            chunks = []
            start = 0
            index = 0
            
            while start < len(text):
                end = start + chunk_size
                chunk_content = text[start:end]
                
                chunks.append({
                    "index": index,
                    "content": chunk_content,
                    "start_char": start,
                    "end_char": min(end, len(text)),
                    "token_count": len(chunk_content.split()),
                    "char_count": len(chunk_content),
                })
                
                preview = chunk_content[:100] + "..." if len(chunk_content) > 100 else chunk_content
                print(f"✂️  청크 {index}: {len(chunk_content)}자 - {preview}")
                
                start += chunk_size - chunk_overlap
                index += 1
            
            return chunks
    
    @staticmethod
    async def chunk_with_metadata(
        text: str,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        metadata: Dict[str, Any] = None,
    ) -> List[Dict[str, Any]]:
        """메타데이터와 함께 청킹"""
        chunks = await TextChunker.chunk_text(text, chunk_size, chunk_overlap)
        
        if metadata:
            for chunk in chunks:
                chunk["metadata"] = metadata
        
        return chunks

