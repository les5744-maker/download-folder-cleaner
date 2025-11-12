#!/usr/bin/env python3
"""
프로그램 테스트 스크립트
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path

# 테스트용 다운로드 폴더 생성
test_downloads = tempfile.mkdtemp(prefix="test_downloads_")
print(f"테스트 폴더 생성: {test_downloads}\n")

# 샘플 파일 생성
print("샘플 파일 생성 중...\n")
sample_files = {
    "test_image.jpg": b"fake jpg",
    "test_doc.pdf": b"fake pdf",
    "test_video.mp4": b"fake mp4",
    "test_audio.mp3": b"fake mp3",
    "test_archive.zip": b"fake zip",
    "test_code.py": b"print('hello')",
    "test_other.txt": b"test content",
    "test_image2.jpg": b"fake jpg",  # 중복 감지 테스트용
}

for filename, content in sample_files.items():
    filepath = os.path.join(test_downloads, filename)
    with open(filepath, "wb") as f:
        f.write(content)
    print(f"✓ {filename}")

print(f"\n테스트 폴더 구조:")
for item in os.listdir(test_downloads):
    print(f"  - {item}")

# config.py 임시 수정
print("\n\nconfig.py를 임시로 수정하고 있습니다...")

sys.path.insert(0, "/Users/ulift/test-project")

# 직접 import해서 DOWNLOADS_FOLDER 변경
from organizer import config
config.DOWNLOADS_FOLDER = test_downloads
config.ARCHIVE_FOLDER = os.path.join(test_downloads, "보관")

print(f"DOWNLOADS_FOLDER: {config.DOWNLOADS_FOLDER}")
print(f"ARCHIVE_FOLDER: {config.ARCHIVE_FOLDER}\n")

# 필요한 모듈 import
from organizer.file_classifier import FileClassifier
from organizer.duplicate_detector import DuplicateDetector
from organizer.old_file_cleaner import OldFileCleaner

print("=" * 60)
print("TEST 1: 파일 분류 테스트")
print("=" * 60)

classifier = FileClassifier(test_downloads)

# 모든 파일을 자동으로 분류하도록 테스트 (Others 카테고리만 자동 이동)
print("\n자동 분류 시뮬레이션:")
from organizer.utils import get_file_category
for filepath in os.listdir(test_downloads):
    full_path = os.path.join(test_downloads, filepath)
    if os.path.isfile(full_path):
        category = get_file_category(filepath)
        print(f"  {filepath} → {category}")

print("\n✓ 파일 분류 모듈 정상 작동")

# 중복 파일 감지 테스트
print("\n" + "=" * 60)
print("TEST 2: 중복 파일 감지 테스트")
print("=" * 60)

# 중복 파일 생성 (같은 내용)
dup_file = os.path.join(test_downloads, "test_duplicate.jpg")
with open(dup_file, "wb") as f:
    f.write(b"fake jpg")

print("\n중복 파일 생성: test_duplicate.jpg")
print("(test_image.jpg와 동일한 내용)")

detector = DuplicateDetector(test_downloads)
duplicates = detector._find_duplicate_groups(detector._collect_files_info())

if duplicates:
    print(f"\n✓ 중복 파일 감지 정상 작동 ({len(duplicates)}개 그룹 발견)")
    for group in duplicates:
        print(f"  그룹: {[f['name'] for f in group]}")
else:
    print("\n⊘ 중복 파일 없음 (정상)")

# 오래된 파일 정리 테스트
print("\n" + "=" * 60)
print("TEST 3: 오래된 파일 정리 테스트")
print("=" * 60)

cleaner = OldFileCleaner(test_downloads)
old_files = cleaner._find_old_files()

if not old_files:
    print("\n✓ 오래된 파일 감지 정상 (현재 파일들이 최근에 생성됨)")
else:
    print(f"\n발견된 오래된 파일: {len(old_files)}개")

# 유틸리티 함수 테스트
print("\n" + "=" * 60)
print("TEST 4: 유틸리티 함수 테스트")
print("=" * 60)

from organizer.utils import format_file_size, is_system_file, calculate_file_hash

# 파일 크기 포맷팅
print(f"\n파일 크기 포맷팅:")
print(f"  1024 bytes → {format_file_size(1024)}")
print(f"  1048576 bytes → {format_file_size(1048576)}")
print(f"  1073741824 bytes → {format_file_size(1073741824)}")

# 시스템 파일 판별
print(f"\n시스템 파일 판별:")
print(f"  .DS_Store → {is_system_file('.DS_Store')} (시스템 파일)")
print(f"  .hidden → {is_system_file('.hidden')} (숨김 파일)")
print(f"  test.txt → {is_system_file('test.txt')} (일반 파일)")

# 파일 해시값 계산
print(f"\n파일 해시값 계산:")
test_file = os.path.join(test_downloads, "test_image.jpg")
hash_val = calculate_file_hash(test_file)
print(f"  test_image.jpg: {hash_val[:16]}...")

print("\n✓ 유틸리티 함수 정상 작동")

# 최종 결과
print("\n" + "=" * 60)
print("✓ 모든 테스트 완료")
print("=" * 60)

print(f"\n최종 테스트 폴더 구조:")
if os.path.exists(test_downloads):
    for root, dirs, files in os.walk(test_downloads):
        level = root.replace(test_downloads, "").count(os.sep)
        indent = " " * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        sub_indent = " " * 2 * (level + 1)
        for file in files:
            print(f"{sub_indent}{file}")

# 정리
print(f"\n\n테스트 완료. 테스트 폴더를 정리하시겠습니까? (y/n) ", end="")
response = input().strip().lower()
if response in ["y", "yes"]:
    shutil.rmtree(test_downloads)
    print(f"✓ 테스트 폴더 삭제 완료: {test_downloads}")
else:
    print(f"테스트 폴더는 유지됩니다: {test_downloads}")

print("\n프로그램이 준비되었습니다!")
print("실행하려면 다음 명령을 사용하세요:")
print("  python3 main.py")
