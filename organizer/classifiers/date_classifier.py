"""
날짜 기반 파일 분류자
파일의 생성/수정 날짜에 따라 분류합니다.
예: 2024년 11월, 올해, 작년, 기타 등
"""

import os
import time
from datetime import datetime, timedelta
from typing import Dict, Optional
from .base_classifier import BaseClassifier


class DateClassifier(BaseClassifier):
    """날짜 기반 파일 분류"""

    # 날짜 분류 방식 옵션
    MODES = {
        "month": "월별 분류 (YYYY-MM 형식)",
        "year": "연도별 분류",
        "age": "파일 나이별 분류 (최근, 1개월, 3개월, 6개월, 오래된 파일)",
        "quarter": "분기별 분류 (Q1, Q2, Q3, Q4)"
    }

    def __init__(self, mode: str = "month"):
        """
        Args:
            mode: 날짜 분류 방식
                - "month": 연월별 (YYYY-MM)
                - "year": 연도별
                - "age": 파일 나이별
                - "quarter": 분기별
        """
        if mode not in self.MODES:
            raise ValueError(f"지원하지 않는 모드: {mode}. {list(self.MODES.keys())}")

        super().__init__(
            name=f"날짜별 분류 ({self.MODES[mode]})",
            description=f"파일의 수정 날짜를 기준으로 {self.MODES[mode].lower()}합니다."
        )
        self.mode = mode

    def classify_file(self, filepath: str) -> Optional[str]:
        """파일의 수정 날짜를 기준으로 카테고리 결정"""
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        try:
            # 파일 수정 시간 가져오기
            mtime = os.path.getmtime(filepath)
            file_date = datetime.fromtimestamp(mtime)

            if self.mode == "month":
                return file_date.strftime("%Y-%m")

            elif self.mode == "year":
                return str(file_date.year)

            elif self.mode == "age":
                return self._classify_by_age(file_date)

            elif self.mode == "quarter":
                quarter = (file_date.month - 1) // 3 + 1
                return f"{file_date.year}-Q{quarter}"

        except (OSError, ValueError):
            return "기타"

        return "기타"

    def _classify_by_age(self, file_date: datetime) -> str:
        """파일 나이 기준으로 분류"""
        today = datetime.now()
        age_days = (today - file_date).days

        if age_days <= 7:
            return "최근 (7일 이내)"
        elif age_days <= 30:
            return "1개월 이내"
        elif age_days <= 90:
            return "3개월 이내"
        elif age_days <= 180:
            return "6개월 이내"
        else:
            return "오래된 파일"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 카테고리 반환"""
        if self.mode == "month":
            return {
                "YYYY-MM": "연월 형식 (예: 2024-11, 2024-10)"
            }
        elif self.mode == "year":
            return {
                "YYYY": "연도 (예: 2024, 2023)"
            }
        elif self.mode == "age":
            return {
                "최근 (7일 이내)": "지난 7일 이내에 생성/수정된 파일",
                "1개월 이내": "1개월 이내에 생성/수정된 파일",
                "3개월 이내": "3개월 이내에 생성/수정된 파일",
                "6개월 이내": "6개월 이내에 생성/수정된 파일",
                "오래된 파일": "6개월 이상 수정되지 않은 파일"
            }
        elif self.mode == "quarter":
            return {
                "YYYY-Q1": "1분기 (1월-3월)",
                "YYYY-Q2": "2분기 (4월-6월)",
                "YYYY-Q3": "3분기 (7월-9월)",
                "YYYY-Q4": "4분기 (10월-12월)"
            }

        return {}
