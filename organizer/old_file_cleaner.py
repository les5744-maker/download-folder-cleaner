"""
오래된 파일 정리 모듈
3개월(90일) 이상 수정되지 않은 파일을 '보관' 폴더로 이동
"""

import os
import shutil
from time import time
from pathlib import Path
from .config import OLD_FILE_DAYS, DOWNLOADS_FOLDER, ARCHIVE_FOLDER
from .utils import (
    is_system_file,
    format_timestamp,
    format_file_size,
    prompt_user,
    display_progress,
    create_directory
)


class OldFileCleaner:
    """오래된 파일 정리 관리"""

    def __init__(self, downloads_folder: str = DOWNLOADS_FOLDER, archive_folder: str = ARCHIVE_FOLDER, days: int = OLD_FILE_DAYS):
        self.downloads_folder = downloads_folder
        self.archive_folder = archive_folder
        self.days = days
        self.threshold_time = time() - (days * 24 * 60 * 60)
        self.archived_files = []

    def clean_old_files(self, show_summary: bool = True) -> dict:
        """오래된 파일을 감지하고 보관 폴더로 이동"""
        print("\n" + "=" * 60)
        print("🗂️  오래된 파일 정리 시작")
        print(f"   ({self.days}일 이상 수정되지 않은 파일)")
        print("=" * 60)

        # 오래된 파일 목록 수집
        old_files = self._find_old_files()

        if not old_files:
            print(f"✓ {self.days}일 이상 된 파일이 없습니다.")
            return {"archived": []}

        print(f"\n{len(old_files)}개의 오래된 파일을 발견했습니다.\n")

        # 사용자에게 파일 목록 표시
        self._display_old_files(old_files)

        # 사용자 확인
        if not prompt_user(f"\n이 파일들을 '{self.archive_folder}' 폴더로 이동할까요?"):
            print("\n취소되었습니다.")
            return {"archived": []}

        # 파일 이동 진행
        print()
        for i, file_info in enumerate(old_files):
            display_progress(i + 1, len(old_files), "이동 중:")
            self._move_to_archive(file_info["path"])

        print("\n")

        if show_summary:
            self._show_summary()

        return {"archived": self.archived_files}

    def _find_old_files(self) -> list:
        """오래된 파일 목록 반환"""
        old_files = []

        try:
            for item in os.listdir(self.downloads_folder):
                filepath = os.path.join(self.downloads_folder, item)

                # 디렉토리, 시스템 파일, 보관 폴더 제외
                if (os.path.isdir(filepath) or is_system_file(item) or
                    filepath == self.archive_folder):
                    continue

                # 파일 수정 시간 확인
                try:
                    modified_time = os.path.getmtime(filepath)
                    if modified_time < self.threshold_time:
                        old_files.append({
                            "path": filepath,
                            "name": item,
                            "modified_time": modified_time,
                            "size": os.path.getsize(filepath)
                        })
                except OSError:
                    continue

        except OSError as e:
            print(f"✗ 폴더 읽기 실패: {e}")

        # 수정 시간 순으로 정렬
        old_files.sort(key=lambda x: x["modified_time"])
        return old_files

    def _display_old_files(self, old_files: list) -> None:
        """오래된 파일 목록 표시"""
        print("오래된 파일 목록:")
        print("-" * 60)

        for i, file_info in enumerate(old_files, 1):
            name = file_info["name"]
            modified = format_timestamp(file_info["modified_time"])
            size = format_file_size(file_info["size"])
            print(f"{i:2d}. {name}")
            print(f"    수정 시간: {modified}")
            print(f"    크기: {size}")

    def _move_to_archive(self, filepath: str) -> bool:
        """파일을 보관 폴더로 이동"""
        filename = os.path.basename(filepath)

        # 보관 폴더 생성
        if not create_directory(self.archive_folder):
            return False

        destination = os.path.join(self.archive_folder, filename)

        # 중복 파일명 처리
        if os.path.exists(destination):
            destination = self._get_unique_filename(destination)
            filename_for_display = os.path.basename(destination)
        else:
            filename_for_display = filename

        try:
            shutil.move(filepath, destination)
            self.archived_files.append({
                "filename": filename,
                "new_name": os.path.basename(destination)
            })
            return True

        except (OSError, shutil.Error) as e:
            print(f"\n✗ 파일 이동 실패: {filename} - {e}")
            return False

    def _get_unique_filename(self, filepath: str) -> str:
        """중복 파일명에 번호 추가"""
        base, ext = os.path.splitext(filepath)
        counter = 1

        while os.path.exists(f"{base}_{counter}{ext}"):
            counter += 1

        return f"{base}_{counter}{ext}"

    def _show_summary(self) -> None:
        """작업 요약 표시"""
        print("=" * 60)
        print("📊 정리 완료 요약")
        print("=" * 60)

        if self.archived_files:
            print(f"\n✓ 보관 완료: {len(self.archived_files)}개 파일")
            for i, item in enumerate(self.archived_files, 1):
                original = item["filename"]
                new_name = item["new_name"]
                if original == new_name:
                    print(f"  {i}. {original}")
                else:
                    print(f"  {i}. {original} → {new_name}")
        else:
            print("\n이동된 파일이 없습니다.")

        print()
