"""
확장자 기반 파일 분류자 (기본값)
파일의 확장자에 따라 미리 정의된 카테고리로 분류합니다.
"""

import os
from typing import Dict, Optional
from .base_classifier import BaseClassifier
from ..config import FILE_CATEGORIES


class ExtensionClassifier(BaseClassifier):
    """확장자별 파일 분류"""

    def __init__(self):
        super().__init__(
            name="확장자별 분류",
            description="파일 확장자에 따라 미리 정의된 카테고리로 자동 분류합니다."
        )
        self.categories = FILE_CATEGORIES.copy()

    def classify_file(self, filepath: str) -> Optional[str]:
        """파일 확장자를 기준으로 카테고리 결정"""
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        # 파일 확장자 추출
        _, ext = os.path.splitext(filename.lower())

        # 카테고리에서 확장자 검색
        for category, info in self.categories.items():
            if ext in info["extensions"]:
                return category

        # 일치하는 카테고리 없으면 Others
        return "Others"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 모든 카테고리 반환"""
        result = {}
        for category, info in self.categories.items():
            extensions = ", ".join(info["extensions"][:3])
            if len(info["extensions"]) > 3:
                extensions += f", ... ({len(info['extensions'])}개)"
            emoji = info.get("emoji", "📁")
            result[category] = f"{emoji} {extensions}" if extensions else "기타 파일"

        return result

    def add_extension(self, category: str, extension: str):
        """새로운 확장자를 카테고리에 추가"""
        if category not in self.categories:
            raise ValueError(f"존재하지 않는 카테고리: {category}")

        ext = extension if extension.startswith('.') else f".{extension}"
        if ext not in self.categories[category]["extensions"]:
            self.categories[category]["extensions"].append(ext)

    def remove_extension(self, category: str, extension: str):
        """카테고리에서 확장자 제거"""
        if category not in self.categories:
            raise ValueError(f"존재하지 않는 카테고리: {category}")

        ext = extension if extension.startswith('.') else f".{extension}"
        if ext in self.categories[category]["extensions"]:
            self.categories[category]["extensions"].remove(ext)

    def add_category(self, category: str, extensions: list, emoji: str = ""):
        """새로운 카테고리 추가"""
        if category in self.categories:
            raise ValueError(f"이미 존재하는 카테고리: {category}")

        self.categories[category] = {
            "extensions": extensions,
            "emoji": emoji
        }

    def remove_category(self, category: str):
        """카테고리 제거"""
        if category in ["Others"]:
            raise ValueError("Others 카테고리는 제거할 수 없습니다.")

        if category in self.categories:
            del self.categories[category]
