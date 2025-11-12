"""
설치파일 및 날짜 기반 분류자
- .dmg, .pkg 파일 → install 폴더
- 나머지 파일 → 날짜별 분류 (최근 7일, 1개월, 3개월, 그 이후)
"""

import os
from datetime import datetime, timedelta
from typing import Dict, Optional
from .base_classifier import BaseClassifier


class InstallerAndDateClassifier(BaseClassifier):
    """설치파일 분리 + 나머지 파일은 날짜별 분류"""

    def __init__(self):
        super().__init__(
            name="설치파일 + 날짜별 분류",
            description="설치 파일(.dmg, .pkg)은 install 폴더로, 나머지는 날짜별로 분류합니다."
        )
        # 설치 파일 확장자
        self.installer_extensions = {'.dmg', '.pkg', '.exe', '.msi', '.deb', '.rpm', '.sh'}

    def classify_file(self, filepath: str) -> Optional[str]:
        """
        파일을 분류하고 카테고리 반환

        설치 파일 → 📦 install
        최근 7일 → 📅 최근 (7일 이내)
        1개월 이내 → 📅 1개월 이내
        3개월 이내 → 📅 3개월 이내
        그 이후 → 📅 보관 (3개월 이상)
        """
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        # 1. 설치 파일 확인
        _, ext = os.path.splitext(filename.lower())
        if ext in self.installer_extensions:
            return "install"

        # 2. 나머지 파일은 날짜로 분류
        try:
            mtime = os.path.getmtime(filepath)
            file_date = datetime.fromtimestamp(mtime)
            return self._classify_by_age(file_date)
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
        else:
            return "보관 (3개월 이상)"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 카테고리 반환"""
        return {
            "install": f"설치 파일 (.{', .'.join(ext.lstrip('.') for ext in self.installer_extensions)})",
            "최근 (7일 이내)": "지난 7일 이내에 생성/수정된 파일",
            "1개월 이내": "7일 초과 1개월 이내의 파일",
            "3개월 이내": "1개월 초과 3개월 이내의 파일",
            "보관 (3개월 이상)": "3개월 이상 수정되지 않은 파일",
            "기타": "날짜 정보를 읽을 수 없는 파일"
        }

    def add_installer_extension(self, extension: str):
        """새로운 설치 파일 확장자 추가"""
        ext = extension if extension.startswith('.') else f".{extension}"
        self.installer_extensions.add(ext.lower())

    def remove_installer_extension(self, extension: str):
        """설치 파일 확장자 제거"""
        ext = extension if extension.startswith('.') else f".{extension}"
        self.installer_extensions.discard(ext.lower())

    def list_installer_extensions(self) -> list:
        """현재 설치 파일 확장자 목록 반환"""
        return sorted(list(self.installer_extensions))

    def reset_installer_extensions(self):
        """기본 설치 파일 확장자로 리셋"""
        self.installer_extensions = {'.dmg', '.pkg', '.exe', '.msi', '.deb', '.rpm', '.sh'}
