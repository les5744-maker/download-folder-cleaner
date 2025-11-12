#!/usr/bin/env python3
"""
커스텀 분류자 테스트: 설치파일 + 날짜별 분류
"""

import os
import sys
import tempfile
import shutil
import time
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from organizer.classifiers import InstallerAndDateClassifier


def test_installer_classification():
    """설치 파일 분류 테스트"""
    print("\n" + "=" * 60)
    print("1️⃣  설치 파일 분류 테스트")
    print("=" * 60)

    classifier = InstallerAndDateClassifier()
    print(f"분류자: {classifier.name}")
    print(f"설명: {classifier.description}\n")

    test_cases = [
        ("installer.dmg", "install"),
        ("setup.pkg", "install"),
        ("setup.exe", "install"),
        ("software.msi", "install"),
        ("script.sh", "install"),
        ("document.pdf", None),  # 날짜로 분류됨
        ("image.jpg", None),  # 날짜로 분류됨
    ]

    passed = 0
    for filename, expected in test_cases:
        filepath = os.path.join("/tmp", filename)
        category = classifier.classify_file(filepath)

        if expected is None:
            # 날짜 기반 분류는 파일이 존재해야 함
            # 여기서는 install이 아닌지만 확인
            status = "✓" if category != "install" else "✗"
            print(f"  {status} {filename:20} → {category}")
        else:
            status = "✓" if category == expected else "✗"
            print(f"  {status} {filename:20} → {category}")
            if category == expected:
                passed += 1

    print(f"\n결과: {passed}/{len([c for c in test_cases if c[1] is not None])} 통과\n")
    return passed == len([c for c in test_cases if c[1] is not None])


def test_date_classification():
    """날짜별 분류 테스트"""
    print("\n" + "=" * 60)
    print("2️⃣  날짜별 분류 테스트")
    print("=" * 60)

    test_dir = tempfile.mkdtemp()
    classifier = InstallerAndDateClassifier()

    try:
        test_cases = [
            ("recent.txt", 2),      # 2일 전
            ("one_week.txt", 8),    # 8일 전
            ("one_month.txt", 40),  # 40일 전
            ("three_month.txt", 100),  # 100일 전
            ("old.txt", 200),       # 200일 전
        ]

        print("\n파일 생성 및 분류:")
        for filename, days_ago in test_cases:
            filepath = os.path.join(test_dir, filename)

            # 파일 생성
            with open(filepath, 'w') as f:
                f.write("test")

            # 파일 시간 설정
            old_timestamp = time.time() - (days_ago * 24 * 60 * 60)
            os.utime(filepath, (old_timestamp, old_timestamp))

            # 분류
            category = classifier.classify_file(filepath)
            print(f"  {filename:20} ({days_ago:3}일 전) → {category}")

        return True

    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def test_extension_management():
    """확장자 관리 테스트"""
    print("\n" + "=" * 60)
    print("3️⃣  확장자 관리 테스트")
    print("=" * 60)

    classifier = InstallerAndDateClassifier()

    # 기본 확장자 확인
    extensions = classifier.list_installer_extensions()
    print(f"\n기본 설치 파일 확장자: {', '.join(sorted(extensions))}")

    # 새로운 확장자 추가
    classifier.add_installer_extension(".iso")
    extensions = classifier.list_installer_extensions()
    print(f"✓ .iso 추가 후: {', '.join(sorted(extensions))}")

    # 파일 분류 테스트
    filepath = os.path.join("/tmp", "image.iso")
    category = classifier.classify_file(filepath)
    assert category == "install", f"기대: install, 실제: {category}"
    print(f"✓ image.iso 분류 확인: {category}")

    # 확장자 제거
    classifier.remove_installer_extension(".iso")
    extensions = classifier.list_installer_extensions()
    print(f"✓ .iso 제거 후: {', '.join(sorted(extensions))}")

    return True


def test_categories():
    """카테고리 목록 테스트"""
    print("\n" + "=" * 60)
    print("4️⃣  카테고리 목록 테스트")
    print("=" * 60)

    classifier = InstallerAndDateClassifier()
    categories = classifier.get_categories()

    print(f"\n사용 가능한 카테고리 ({len(categories)}개):\n")
    for category, description in categories.items():
        print(f"  {category}")
        print(f"    → {description}\n")

    return True


def test_mixed_files():
    """혼합 파일 분류 테스트"""
    print("\n" + "=" * 60)
    print("5️⃣  혼합 파일 분류 테스트")
    print("=" * 60)

    test_dir = tempfile.mkdtemp()
    classifier = InstallerAndDateClassifier()

    try:
        # 다양한 파일 생성
        test_files = [
            ("Software_Installer.dmg", 0),      # 설치 파일 (최근)
            ("Python_Setup.pkg", 0),            # 설치 파일 (최근)
            ("document.pdf", 2),                # 최근 (2일 전)
            ("presentation.pptx", 10),          # 1개월 이내 (10일 전)
            ("archive.zip", 50),                # 3개월 이내 (50일 전)
            ("old_backup.tar.gz", 150),         # 3개월 이상 (150일 전)
        ]

        print("\n파일 생성 및 분류:\n")
        results = {}

        for filename, days_ago in test_files:
            filepath = os.path.join(test_dir, filename)

            # 파일 생성
            with open(filepath, 'wb') as f:
                f.write(b"test content")

            # 파일 시간 설정
            if days_ago > 0:
                old_timestamp = time.time() - (days_ago * 24 * 60 * 60)
                os.utime(filepath, (old_timestamp, old_timestamp))

            # 분류
            category = classifier.classify_file(filepath)
            results[filename] = category

            print(f"  {filename:25} → {category}")

        # 결과 확인
        print("\n분류 결과 요약:")
        install_files = [k for k, v in results.items() if v == "install"]
        date_files = [k for k, v in results.items() if k not in install_files]

        print(f"  install: {len(install_files)}개")
        for f in install_files:
            print(f"    - {f}")

        print(f"  날짜별: {len(date_files)}개")
        for f in date_files:
            print(f"    - {f}")

        return len(install_files) == 2 and len(date_files) == 4

    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def run_all_tests():
    """모든 테스트 실행"""
    print("\n" + "=" * 60)
    print("🧪 커스텀 분류자 테스트")
    print("설치파일 + 날짜별 분류")
    print("=" * 60)

    tests = [
        ("설치 파일 분류", test_installer_classification),
        ("날짜별 분류", test_date_classification),
        ("확장자 관리", test_extension_management),
        ("카테고리 목록", test_categories),
        ("혼합 파일 분류", test_mixed_files),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ 테스트 실패: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))

    # 최종 결과
    print("\n" + "=" * 60)
    print("📊 테스트 결과 요약")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {test_name}")

    print(f"\n총 {passed}/{total} 테스트 통과 ({100*passed//total}%)")

    if passed == total:
        print("\n🎉 모든 테스트 통과!")
        return True
    else:
        print(f"\n⚠️  {total - passed}개 테스트 실패")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
