"""
중복 파일 감지 모듈
파일명, 확장자, 파일 크기, 해시값을 비교하여 중복 파일 감지
"""

import os
from pathlib import Path
from collections import defaultdict
from .config import DOWNLOADS_FOLDER
from .utils import (
    is_system_file,
    get_file_info,
    format_file_size,
    prompt_user,
    display_progress,
    calculate_file_hash
)


class DuplicateDetector:
    """중복 파일 감지 및 관리"""

    def __init__(self, downloads_folder: str = DOWNLOADS_FOLDER):
        self.downloads_folder = downloads_folder
        self.deleted_files = []

    def find_duplicates(self, show_summary: bool = True) -> dict:
        """중복 파일 감지"""
        print("\n" + "=" * 60)
        print("🔍 중복 파일 감지 시작")
        print("=" * 60)

        # 파일 정보 수집
        files_info = self._collect_files_info()

        if not files_info:
            print("✓ 검사할 파일이 없습니다.")
            return {"duplicates": [], "deleted": []}

        print(f"\n총 {len(files_info)}개의 파일을 검사합니다.\n")

        # 중복 파일 그룹화
        duplicates = self._find_duplicate_groups(files_info)

        if not duplicates:
            print("✓ 중복 파일이 없습니다.")
            return {"duplicates": [], "deleted": []}

        print(f"\n{len(duplicates)}개의 중복 파일 그룹을 발견했습니다.\n")

        # 사용자에게 각 그룹 확인
        for group_num, group in enumerate(duplicates, 1):
            self._handle_duplicate_group(group, group_num)

        if show_summary:
            self._show_summary(duplicates)

        return {
            "duplicates": duplicates,
            "deleted": self.deleted_files
        }

    def _collect_files_info(self) -> list:
        """모든 파일의 정보 수집"""
        files_info = []

        try:
            for root, dirs, files in os.walk(self.downloads_folder):
                # 보관 폴더는 제외
                dirs[:] = [d for d in dirs if d != "보관"]

                for filename in files:
                    if is_system_file(filename):
                        continue

                    filepath = os.path.join(root, filename)
                    file_info = get_file_info(filepath)

                    if file_info:
                        files_info.append(file_info)

        except OSError as e:
            print(f"✗ 폴더 읽기 실패: {e}")

        return files_info

    def _find_duplicate_groups(self, files_info: list) -> list:
        """중복 파일 그룹화"""
        # 먼저 파일 크기로 그룹화 (빠른 체크)
        size_groups = defaultdict(list)
        for info in files_info:
            size_groups[info["size"]].append(info)

        # 같은 크기의 그룹 중 2개 이상인 경우만 해시값 비교
        duplicate_groups = []

        for size, group in size_groups.items():
            if len(group) < 2:
                continue

            # 해시값 계산
            print(f"해시값 계산 중: {format_file_size(size)} 크기의 파일 {len(group)}개... ", end="", flush=True)

            for file_info in group:
                if not file_info["hash"]:
                    file_info["hash"] = calculate_file_hash(file_info["path"])

            # 해시값 기반으로 중복 그룹화
            hash_groups = defaultdict(list)
            for file_info in group:
                hash_groups[file_info["hash"]].append(file_info)

            # 실제 중복 그룹만 추출
            for hash_val, duplicate_group in hash_groups.items():
                if len(duplicate_group) > 1:
                    duplicate_groups.append(duplicate_group)

            print("완료")

        return duplicate_groups

    def _handle_duplicate_group(self, group: list, group_num: int) -> None:
        """중복 파일 그룹 처리"""
        print("\n" + "-" * 60)
        print(f"📑 중복 파일 그룹 #{group_num}")
        print("-" * 60)

        # 파일 목록 표시
        for i, file_info in enumerate(group, 1):
            path = file_info["path"]
            size = format_file_size(file_info["size"])
            print(f"{i}. {file_info['name']}")
            print(f"   경로: {path}")
            print(f"   크기: {size}")

        # 사용자 선택
        print("\n선택 옵션:")
        print("  1. 아무것도 삭제하지 않기 (기본값)")
        for i in range(len(group)):
            print(f"  {i+2}. {i+1}번 파일만 유지하고 나머지 삭제")
        print(f"  {len(group)+2}. 모두 삭제")

        choice = input(f"\n삭제할 파일을 선택하세요 (1-{len(group)+2}): ").strip()

        try:
            choice_num = int(choice)

            if choice_num == 1:
                print("✓ 건너뛰기")
                return
            elif choice_num == len(group) + 2:
                # 모두 삭제
                confirm = prompt_user("\n정말 모든 파일을 삭제할까요?", default="n")
                if confirm:
                    for file_info in group:
                        self._delete_file(file_info)
            elif 2 <= choice_num <= len(group) + 1:
                # 특정 파일 유지
                keep_index = choice_num - 2
                keep_file = group[keep_index]

                print(f"\n✓ '{keep_file['name']}'을(를) 유지합니다.")

                # 나머지 파일 삭제 확인
                confirm = prompt_user("나머지 파일을 삭제할까요?")
                if confirm:
                    for i, file_info in enumerate(group):
                        if i != keep_index:
                            self._delete_file(file_info)
            else:
                print("✗ 유효하지 않은 선택입니다.")

        except ValueError:
            print("✗ 숫자를 입력해주세요.")

    def _delete_file(self, file_info: dict) -> bool:
        """파일 삭제"""
        filepath = file_info["path"]
        filename = file_info["name"]

        try:
            os.remove(filepath)
            print(f"✓ '{filename}' 삭제 완료")
            self.deleted_files.append(filename)
            return True

        except OSError as e:
            print(f"✗ 파일 삭제 실패: {filename} - {e}")
            return False

    def _show_summary(self, duplicates: list) -> None:
        """작업 요약 표시"""
        print("\n" + "=" * 60)
        print("📊 중복 감지 완료 요약")
        print("=" * 60)

        if self.deleted_files:
            print(f"\n✓ 삭제 완료: {len(self.deleted_files)}개 파일")
            for filename in self.deleted_files:
                print(f"  - {filename}")
        else:
            print("\n삭제된 파일이 없습니다.")

        print()
