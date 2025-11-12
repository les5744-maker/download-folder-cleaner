"""
기본 분류자 인터페이스
모든 사용자 정의 분류자는 이 클래스를 상속해야 합니다.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
import os


class BaseClassifier(ABC):
    """
    모든 분류자의 기본 인터페이스

    분류자는 다운로드 폴더의 파일들을 규칙에 따라 카테고리로 분류합니다.
    """

    def __init__(self, name: str, description: str):
        """
        Args:
            name: 분류자 이름 (예: "확장자별", "날짜별")
            description: 분류자 설명
        """
        self.name = name
        self.description = description
        self.moved_files = []
        self.skipped_files = []

    @abstractmethod
    def classify_file(self, filepath: str) -> Optional[str]:
        """
        단일 파일을 분류하고 카테고리를 반환합니다.

        Args:
            filepath: 파일의 전체 경로

        Returns:
            분류할 카테고리 이름, 또는 None if 분류 불가
        """
        pass

    @abstractmethod
    def get_categories(self) -> Dict[str, str]:
        """
        이 분류자가 사용하는 모든 카테고리를 반환합니다.

        Returns:
            {카테고리명: 설명} 형태의 딕셔너리
        """
        pass

    def get_info(self) -> Dict:
        """분류자 정보를 딕셔너리로 반환"""
        return {
            "name": self.name,
            "description": self.description,
            "categories": self.get_categories()
        }

    def validate(self, filepath: str) -> bool:
        """
        파일이 이 분류자로 분류할 수 있는 파일인지 확인합니다.
        기본값: 항상 True (필요하면 서브클래스에서 오버라이드)
        """
        return True

    def should_skip_file(self, filename: str) -> bool:
        """
        파일을 건너뛸지 여부를 결정합니다.
        시스템 파일이나 숨김 파일은 기본값으로 건너뜁니다.
        """
        if filename.startswith('.'):
            return True
        if filename.startswith('~'):
            return True
        if filename in {'.DS_Store', 'Thumbs.db', 'desktop.ini'}:
            return True
        return False

    def record_moved_file(self, filename: str, category: str):
        """이동된 파일 기록"""
        self.moved_files.append({"filename": filename, "category": category})

    def record_skipped_file(self, filename: str):
        """건너뛴 파일 기록"""
        self.skipped_files.append(filename)

    def reset_stats(self):
        """통계 초기화"""
        self.moved_files = []
        self.skipped_files = []

    def get_stats(self) -> Dict:
        """작업 통계 반환"""
        return {
            "moved_count": len(self.moved_files),
            "skipped_count": len(self.skipped_files),
            "moved_files": self.moved_files,
            "skipped_files": self.skipped_files
        }
