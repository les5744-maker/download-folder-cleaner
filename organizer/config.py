"""
설정 및 상수 정의
"""

import os
from pathlib import Path

# 기본 경로 설정
DOWNLOADS_FOLDER = str(Path.home() / "Downloads")
ARCHIVE_FOLDER = os.path.join(DOWNLOADS_FOLDER, "보관")

# 파일 분류 카테고리
FILE_CATEGORIES = {
    "Images": {
        "extensions": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"],
        "emoji": ""
    },
    "Documents": {
        "extensions": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".rtf", ".odt"],
        "emoji": ""
    },
    "Videos": {
        "extensions": [".mp4", ".avi", ".mkv", ".mov", ".flv", ".wmv", ".webm", ".m4v", ".mpg", ".mpeg"],
        "emoji": ""
    },
    "Audio": {
        "extensions": [".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg", ".wma", ".aiff"],
        "emoji": ""
    },
    "Archives": {
        "extensions": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso"],
        "emoji": ""
    },
    "Code": {
        "extensions": [".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".cpp", ".c", ".cs", ".go", ".rs", ".php", ".rb", ".swift", ".kt", ".html", ".css", ".json", ".xml", ".yaml", ".yml", ".sh", ".bash"],
        "emoji": ""
    },
    "Others": {
        "extensions": [],
        "emoji": ""
    }
}

# 오래된 파일 기준 (일수)
OLD_FILE_DAYS = 90

# 시스템 파일 제외 목록
SYSTEM_PREFIXES = (".", "~")
SYSTEM_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}

# 모니터링 설정
MONITOR_INTERVAL = 1  # 초 단위
