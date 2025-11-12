"""
파일 크기 기반 분류자
파일의 용량에 따라 분류합니다.
예: 작은 파일, 중간 파일, 큰 파일, 초대형 파일
"""

import os
from typing import Dict, Optional
from .base_classifier import BaseClassifier


class SizeClassifier(BaseClassifier):
    """파일 크기 기반 분류"""

    def __init__(self, size_ranges: Dict[str, tuple] = None):
        """
        Args:
            size_ranges: {카테고리: (최소_바이트, 최대_바이트)}
                        예: {"작은 파일": (0, 1024*1024), "중간 파일": (1024*1024, 100*1024*1024)}
        """
        super().__init__(
            name="파일 크기별 분류",
            description="파일 용량을 기준으로 분류합니다."
        )
        self.size_ranges = size_ranges or self._default_ranges()

    def _default_ranges(self) -> Dict[str, tuple]:
        """기본 크기 범위"""
        return {
            "초소형 (0-1MB)": (0, 1 * 1024 * 1024),
            "소형 (1-10MB)": (1 * 1024 * 1024, 10 * 1024 * 1024),
            "중형 (10-100MB)": (10 * 1024 * 1024, 100 * 1024 * 1024),
            "대형 (100MB-1GB)": (100 * 1024 * 1024, 1 * 1024 * 1024 * 1024),
            "초대형 (1GB+)": (1 * 1024 * 1024 * 1024, float('inf'))
        }

    def classify_file(self, filepath: str) -> Optional[str]:
        """파일 크기를 기준으로 카테고리 결정"""
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        try:
            file_size = os.path.getsize(filepath)

            # 크기 범위에 맞는 카테고리 찾기
            for category, (min_size, max_size) in self.size_ranges.items():
                if min_size <= file_size < max_size:
                    return category

        except OSError:
            return None

        return None

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 크기 범위 반환"""
        result = {}
        for category, (min_size, max_size) in self.size_ranges.items():
            min_str = self._format_size(min_size)
            if max_size == float('inf'):
                max_str = "무제한"
            else:
                max_str = self._format_size(max_size)
            result[category] = f"{min_str} ~ {max_str}"

        return result

    def _format_size(self, size_bytes: int) -> str:
        """바이트를 읽기 쉬운 형식으로 변환"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f}{unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f}PB"

    def add_size_range(self, category: str, min_size_mb: float, max_size_mb: float):
        """새로운 크기 범위 추가"""
        if category in self.size_ranges:
            raise ValueError(f"이미 존재하는 범위: {category}")

        min_bytes = int(min_size_mb * 1024 * 1024)
        max_bytes = int(max_size_mb * 1024 * 1024) if max_size_mb > 0 else float('inf')

        self.size_ranges[category] = (min_bytes, max_bytes)

    def remove_size_range(self, category: str):
        """크기 범위 제거"""
        if category in self.size_ranges:
            del self.size_ranges[category]

    def modify_size_range(self, category: str, min_size_mb: float, max_size_mb: float):
        """기존 크기 범위 수정"""
        if category not in self.size_ranges:
            raise ValueError(f"존재하지 않는 범위: {category}")

        min_bytes = int(min_size_mb * 1024 * 1024)
        max_bytes = int(max_size_mb * 1024 * 1024) if max_size_mb > 0 else float('inf')

        self.size_ranges[category] = (min_bytes, max_bytes)
