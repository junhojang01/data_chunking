"""
이미지 처리 유틸리티
"""
from pathlib import Path
from typing import Tuple


def get_image_dimensions(image_path: str) -> Tuple[int, int]:
    """
    이미지 크기 반환
    
    TODO: Pillow 사용
    """
    # from PIL import Image
    # with Image.open(image_path) as img:
    #     return img.size
    return (0, 0)


def compress_image(image_path: str, output_path: str, quality: int = 85) -> str:
    """
    이미지 압축
    
    TODO: Pillow 사용
    """
    # from PIL import Image
    # with Image.open(image_path) as img:
    #     img.save(output_path, optimize=True, quality=quality)
    # return output_path
    return output_path


def convert_image_format(image_path: str, output_format: str = "PNG") -> str:
    """
    이미지 포맷 변환
    
    TODO: Pillow 사용
    """
    # from PIL import Image
    # path = Path(image_path)
    # output_path = path.with_suffix(f".{output_format.lower()}")
    # with Image.open(image_path) as img:
    #     img.save(output_path, format=output_format)
    # return str(output_path)
    return image_path

