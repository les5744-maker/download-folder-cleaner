"""
파일 분류 모듈
여러 분류 방식(확장자, 날짜, 주제, 크기 등)을 지원하는 플러그인 기반 분류자
"""

import os
import shutil
from pathlib import Path
from .config import FILE_CATEGORIES, DOWNLOADS_FOLDER
from .utils import is_system_file, get_file_category, prompt_user, display_progress, create_directory
from .classifier_manager import ClassifierManager
from .classifiers import BaseClassifier


class FileClassifier:
    """파일 분류 및 이동 관리"""

    def __init__(self, downloads_folder: str = DOWNLOADS_FOLDER, classifier_key: str = None):
        self.downloads_folder = downloads_folder
        self.moved_files = []
        self.skipped_files = []

        # 분류자 관리자 초기화
        self.classifier_manager = ClassifierManager(downloads_folder)

        # 특정 분류자 설정 (없으면 저장된 기본값 사용)
        if classifier_key:
            self.classifier_manager.set_current_classifier(classifier_key)

        self.current_classifier = self.classifier_manager.get_current_classifier()

    def classify_files(self, show_summary: bool = True) -> dict:
        """다운로드 폴더의 파일을 현재 분류자를 사용하여 분류 및 이동"""
        print("\n" + "=" * 60)
        print(f"📋 파일 분류 시작 ({self.current_classifier.name})")
        print("=" * 60)

        # 분류할 파일 목록 수집
        files_to_classify = self._get_files_to_classify()

        if not files_to_classify:
            print("✓ 분류할 파일이 없습니다.")
            return {"moved": [], "skipped": []}

        print(f"\n총 {len(files_to_classify)}개의 파일을 분류합니다.\n")

        # 파일 분류 진행
        for i, filepath in enumerate(files_to_classify):
            display_progress(i + 1, len(files_to_classify), "분류 중:")
            filename = os.path.basename(filepath)

            # 현재 분류자를 사용하여 카테고리 결정
            category = self.current_classifier.classify_file(filepath)

            if category is None:
                self.skipped_files.append(filename)
                continue

            # Others나 특정 조건에서는 자동 이동
            if self._should_auto_move(category):
                success = self._move_file(filepath, category, auto_move=True)
            else:
                # 다른 카테고리는 사용자 확인
                success = self._move_file_with_confirmation(filepath, category)

            if not success:
                self.skipped_files.append(filename)

        print("\n")

        if show_summary:
            self._show_summary()

        return {
            "moved": self.moved_files,
            "skipped": self.skipped_files
        }

    def _get_files_to_classify(self) -> list:
        """분류할 파일 목록 반환 (시스템 파일 제외)"""
        files = []
        try:
            for item in os.listdir(self.downloads_folder):
                filepath = os.path.join(self.downloads_folder, item)

                # 디렉토리, 시스템 파일 제외
                if os.path.isdir(filepath) or is_system_file(item):
                    continue

                files.append(filepath)
        except OSError as e:
            print(f"✗ 폴더 읽기 실패: {e}")

        return files

    def _move_file_with_confirmation(self, filepath: str, category: str) -> bool:
        """사용자 확인을 받고 파일 이동"""
        filename = os.path.basename(filepath)

        # 파일이 이미 해당 카테고리 폴더에 있으면 이동 안 함
        if self._is_file_in_category(filepath, category):
            return True

        # 사용자에게 확인 (카테고리 이모지 가져오기)
        emoji = self._get_category_emoji(category)
        if prompt_user(f"{emoji} '{filename}'을(를) {category} 폴더로 이동할까요?"):
            return self._move_file(filepath, category)
        else:
            return False

    def _move_file(self, filepath: str, category: str, auto_move: bool = False) -> bool:
        """파일을 해당 카테고리 폴더로 이동"""
        filename = os.path.basename(filepath)
        category_folder = os.path.join(self.downloads_folder, category)

        # 카테고리 폴더 생성
        if not create_directory(category_folder):
            return False

        destination = os.path.join(category_folder, filename)

        # 중복 파일명 처리
        if os.path.exists(destination):
            destination = self._get_unique_filename(destination)

        try:
            shutil.move(filepath, destination)
            emoji = self._get_category_emoji(category)

            if auto_move:
                print(f"\n✓ '{filename}' → {emoji} {category} 폴더로 이동 완료")
            else:
                print(f"✓ '{filename}' → {emoji} {category} 폴더로 이동 완료")

            self.moved_files.append({"filename": filename, "category": category})
            return True

        except (OSError, shutil.Error) as e:
            print(f"\n✗ 파일 이동 실패: {filename} - {e}")
            return False

    def _is_file_in_category(self, filepath: str, category: str) -> bool:
        """파일이 이미 해당 카테고리 폴더에 있는지 확인"""
        category_folder = os.path.join(self.downloads_folder, category)
        return os.path.dirname(filepath) == category_folder

    def _get_unique_filename(self, filepath: str) -> str:
        """중복 파일명에 번호 추가"""
        base, ext = os.path.splitext(filepath)
        counter = 1

        while os.path.exists(f"{base}_{counter}{ext}"):
            counter += 1

        return f"{base}_{counter}{ext}"

    def _should_auto_move(self, category: str) -> bool:
        """
        자동으로 이동할지 사용자 확인이 필요한지 결정
        기본값: Others와 날짜/크기 관련 카테고리는 자동 이동
        """
        # Others 카테고리는 항상 자동 이동
        if category == "Others" or category == "기타":
            return True

        # 날짜 분류의 경우 자동 이동
        if any(marker in category for marker in ["2024", "2023", "2025", "Q1", "Q2", "Q3", "Q4", "최근", "개월", "보관"]):
            return True

        # 크기 분류의 경우 자동 이동
        if any(marker in category for marker in ["초소형", "소형", "중형", "대형", "초대형"]):
            return True

        # install 폴더는 자동 이동
        if category == "install":
            return True

        return False

    def _get_category_emoji(self, category: str) -> str:
        """카테고리의 이모지 가져오기"""
        # 기본 FILE_CATEGORIES에서 찾기
        if category in FILE_CATEGORIES:
            return FILE_CATEGORIES[category].get("emoji", "📁")

        # 이모지가 이미 포함되어 있으면 추출
        for char in category:
            import unicodedata
            if unicodedata.category(char)[0] == 'S':  # Symbol category
                return char

        return "📁"

    def _show_summary(self) -> None:
        """작업 요약 표시"""
        print("\n" + "=" * 60)
        print("📊 분류 완료 요약")
        print("=" * 60)

        if self.moved_files:
            print(f"\n✓ 이동 완료: {len(self.moved_files)}개 파일")
            for item in self.moved_files:
                emoji = self._get_category_emoji(item["category"])
                print(f"  - {emoji} {item['filename']} → {item['category']}")

        if self.skipped_files:
            print(f"\n⊘ 건너뜬 파일: {len(self.skipped_files)}개")
            for filename in self.skipped_files:
                print(f"  - {filename}")

        print()
