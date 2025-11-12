"""
유틸리티 함수 모음
"""

import os
import hashlib
from pathlib import Path
from datetime import datetime
from .config import SYSTEM_PREFIXES, SYSTEM_FILES, FILE_CATEGORIES


def is_system_file(filename: str) -> bool:
    """시스템 파일 또는 숨김 파일 여부 확인"""
    if filename in SYSTEM_FILES:
        return True
    if any(filename.startswith(prefix) for prefix in SYSTEM_PREFIXES):
        return True
    return False


def get_file_category(filename: str) -> str:
    """파일 확장자를 기반으로 카테고리 결정"""
    ext = Path(filename).suffix.lower()

    for category, info in FILE_CATEGORIES.items():
        if ext in info["extensions"]:
            return category

    return "Others"


def calculate_file_hash(filepath: str, chunk_size: int = 8192) -> str:
    """파일 해시값 계산 (SHA256)"""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(chunk_size), b""):
                sha256_hash.update(chunk)
        return sha256_hash.hexdigest()
    except (OSError, IOError):
        return ""


def get_file_info(filepath: str) -> dict:
    """파일 정보 수집"""
    try:
        stat_info = os.stat(filepath)
        return {
            "path": filepath,
            "name": os.path.basename(filepath),
            "size": stat_info.st_size,
            "modified_time": stat_info.st_mtime,
            "hash": calculate_file_hash(filepath)
        }
    except (OSError, IOError):
        return None


def format_timestamp(timestamp: float) -> str:
    """타임스탬프를 읽기 쉬운 형식으로 변환"""
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")


def format_file_size(size_bytes: int) -> str:
    """파일 크기를 읽기 쉬운 형식으로 변환"""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f}{unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f}TB"


def prompt_user(message: str, default: str = "n") -> bool:
    """사용자에게 yes/no 질문"""
    valid_inputs = {"y": True, "yes": True, "n": False, "no": False}

    while True:
        user_input = input(f"{message} (y/n) [기본: {default}]: ").strip().lower()

        if not user_input:
            return valid_inputs.get(default, False)

        if user_input in valid_inputs:
            return valid_inputs[user_input]

        print("유효하지 않은 입력입니다. 'y' 또는 'n'을 입력해주세요.")


def display_progress(current: int, total: int, prefix: str = "") -> None:
    """진행 상황 표시"""
    if total == 0:
        return

    progress = current / total
    bar_length = 30
    filled = int(bar_length * progress)
    bar = "█" * filled + "░" * (bar_length - filled)

    percentage = int(progress * 100)
    print(f"\r{prefix} [{bar}] {percentage}% ({current}/{total})", end="", flush=True)


def create_directory(path: str) -> bool:
    """디렉토리 생성"""
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except OSError as e:
        print(f"✗ 디렉토리 생성 실패: {path} - {e}")
        return False
