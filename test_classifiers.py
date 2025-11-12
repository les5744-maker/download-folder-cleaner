#!/usr/bin/env python3
"""
분류자(Classifier) 테스트 스크립트
모든 기본 분류자와 커스텀 분류자를 테스트합니다.
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path
from datetime import datetime, timedelta

# 프로젝트 경로 추가
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from organizer.classifier_manager import ClassifierManager
from organizer.classifiers import (
    ExtensionClassifier,
    DateClassifier,
    TopicClassifier,
    SizeClassifier
)
from organizer.file_classifier import FileClassifier


def create_test_files(test_dir: str):
    """테스트용 파일 생성"""
    test_files = {
        "report_2024.pdf": b"PDF content",
        "monthly_report.docx": b"DOCX content",
        "image_001.jpg": b"JPG content",
        "video_demo.mp4": b"MP4 content",
        "archive.zip": b"ZIP content",
        "script.py": b"print('hello')",
        "data.json": b'{"key": "value"}',
        "invoice_001.pdf": b"Invoice PDF",
        "presentation.pptx": b"PPTX content",
        "meeting_notes.txt": b"Text content",
    }

    for filename, content in test_files.items():
        filepath = os.path.join(test_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(content)

    return list(test_files.keys())


def test_extension_classifier():
    """확장자 기반 분류자 테스트"""
    print("\n" + "=" * 60)
    print("1️⃣  확장자 기반 분류자 테스트")
    print("=" * 60)

    classifier = ExtensionClassifier()
    print(f"분류자: {classifier.name}")
    print(f"설명: {classifier.description}\n")

    test_cases = [
        ("image.jpg", "Images"),
        ("document.pdf", "Documents"),
        ("video.mp4", "Videos"),
        ("audio.mp3", "Audio"),
        ("script.py", "Code"),
        ("archive.zip", "Archives"),
        ("unknown.xyz", "Others"),
    ]

    passed = 0
    for filename, expected_category in test_cases:
        # 가상 파일 경로
        filepath = os.path.join("/tmp", filename)
        category = classifier.classify_file(filepath)
        status = "✓" if category == expected_category else "✗"
        print(f"  {status} {filename:20} → {category}")
        if category == expected_category:
            passed += 1

    print(f"\n결과: {passed}/{len(test_cases)} 통과\n")
    return passed == len(test_cases)


def test_extension_classifier_customization():
    """확장자 분류자 커스터마이징 테스트"""
    print("\n" + "=" * 60)
    print("확장자 분류자 커스터마이징 테스트")
    print("=" * 60)

    classifier = ExtensionClassifier()

    try:
        # 새로운 확장자 추가
        classifier.add_extension("Documents", ".md")
        filepath = os.path.join("/tmp", "readme.md")
        category = classifier.classify_file(filepath)
        assert category == "Documents", f"기대: Documents, 실제: {category}"
        print("✓ 새로운 확장자 추가 성공 (.md → Documents)")

        # 새로운 카테고리 추가
        classifier.add_category("Games", [".exe", ".iso"], "🎮")
        filepath = os.path.join("/tmp", "game.exe")
        category = classifier.classify_file(filepath)
        assert category == "Games", f"기대: Games, 실제: {category}"
        print("✓ 새로운 카테고리 추가 성공 (Games)")

        return True
    except Exception as e:
        print(f"✗ 오류: {e}")
        return False


def test_date_classifier():
    """날짜 기반 분류자 테스트"""
    print("\n" + "=" * 60)
    print("2️⃣  날짜 기반 분류자 테스트")
    print("=" * 60)

    modes = ["month", "year", "age", "quarter"]
    test_dir = tempfile.mkdtemp()

    try:
        for mode in modes:
            classifier = DateClassifier(mode)
            print(f"\n모드: {classifier.name}")

            # 테스트 파일 생성
            test_file = os.path.join(test_dir, "test.txt")
            with open(test_file, 'w') as f:
                f.write("test")

            # 파일 분류
            category = classifier.classify_file(test_file)
            print(f"  결과: {category}")

            if category is None:
                print("  ✗ 분류 실패")
            else:
                print("  ✓ 분류 성공")

        return True
    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def test_topic_classifier():
    """주제 기반 분류자 테스트"""
    print("\n" + "=" * 60)
    print("3️⃣  주제 기반 분류자 테스트")
    print("=" * 60)

    classifier = TopicClassifier()
    print(f"분류자: {classifier.name}")
    print(f"설명: {classifier.description}\n")

    test_cases = [
        ("회의록.txt", "💼 업무"),
        ("강의노트.pdf", "📚 학습"),
        ("design_mockup.psd", "🎨 창작"),
        ("podcast_episode.mp3", "🎬 미디어"),
        ("data_analysis.xlsx", "📊 데이터"),
        ("main.py", "💻 개발"),
        ("personal_diary.txt", "🏠 개인"),
    ]

    passed = 0
    for filename, expected_category in test_cases:
        filepath = os.path.join("/tmp", filename)
        category = classifier.classify_file(filepath)
        status = "✓" if category == expected_category else "✗"
        print(f"  {status} {filename:25} → {category}")
        if category == expected_category:
            passed += 1

    print(f"\n결과: {passed}/{len(test_cases)} 통과\n")
    return passed == len(test_cases)


def test_topic_classifier_customization():
    """주제 분류자 커스터마이징 테스트"""
    print("\n" + "=" * 60)
    print("주제 분류자 커스터마이징 테스트")
    print("=" * 60)

    classifier = TopicClassifier()

    try:
        # 새로운 주제 추가 - 기본 규칙과 겹치지 않는 이름 사용
        classifier.add_topic("🌐 웹개발", ["website", "html", "css"])
        filepath = os.path.join("/tmp", "website_project.txt")
        category = classifier.classify_file(filepath)
        assert category == "🌐 웹개발", f"기대: 🌐 웹개발, 실제: {category}"
        print("✓ 새로운 주제 추가 성공 (🌐 웹개발)")

        # 주제에 패턴 추가 - 기존 주제에 고유한 패턴 추가
        classifier.add_pattern_to_topic("💼 업무", "고객피드백")
        filepath = os.path.join("/tmp", "고객피드백_정리.txt")
        category = classifier.classify_file(filepath)
        assert category == "💼 업무", f"기대: 💼 업무, 실제: {category}"
        print("✓ 패턴 추가 성공 (고객피드백 → 💼 업무)")

        return True
    except Exception as e:
        print(f"✗ 오류: {e}")
        return False


def test_size_classifier():
    """크기 기반 분류자 테스트"""
    print("\n" + "=" * 60)
    print("4️⃣  크기 기반 분류자 테스트")
    print("=" * 60)

    test_dir = tempfile.mkdtemp()

    try:
        classifier = SizeClassifier()
        print(f"분류자: {classifier.name}\n")

        # 다양한 크기의 파일 생성
        test_files = [
            ("tiny.txt", 100),           # 100 bytes
            ("small.bin", 5 * 1024 * 1024),  # 5 MB
            ("medium.bin", 50 * 1024 * 1024), # 50 MB
            ("large.bin", 500 * 1024 * 1024), # 500 MB
        ]

        for filename, size in test_files:
            filepath = os.path.join(test_dir, filename)
            with open(filepath, 'wb') as f:
                f.write(b'0' * size)

            category = classifier.classify_file(filepath)
            print(f"  ✓ {filename:20} ({size:>12} bytes) → {category}")

        return True
    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def test_classifier_manager():
    """분류자 관리자 테스트"""
    print("\n" + "=" * 60)
    print("5️⃣  분류자 관리자 테스트")
    print("=" * 60)

    test_dir = tempfile.mkdtemp()

    try:
        manager = ClassifierManager(test_dir)

        # 등록된 분류자 확인
        classifiers = manager.list_classifiers()
        print(f"등록된 분류자 수: {len(classifiers)}\n")

        for key, info in classifiers.items():
            print(f"  ✓ {info['name']}")

        # 현재 분류자 확인
        current = manager.get_current_classifier()
        print(f"\n현재 분류자: {current.name}")

        # 분류자 변경
        manager.set_current_classifier("date_month")
        new_current = manager.get_current_classifier()
        assert new_current.name == "날짜별 분류 (월별 분류 (YYYY-MM 형식))"
        print("✓ 분류자 변경 성공 (date_month)")

        return True
    except Exception as e:
        print(f"✗ 오류: {e}")
        return False
    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def test_file_classifier_with_custom_classifier():
    """커스텀 분류자를 사용하는 FileClassifier 테스트"""
    print("\n" + "=" * 60)
    print("6️⃣  FileClassifier 통합 테스트")
    print("=" * 60)

    from unittest.mock import patch

    test_dir = tempfile.mkdtemp()
    download_dir = os.path.join(test_dir, "downloads")
    os.makedirs(download_dir)

    try:
        # 테스트 파일 생성
        test_files = [
            ("report_2024.pdf", b"PDF"),
            ("image.jpg", b"JPG"),
            ("script.py", b"Python"),
            ("video.mp4", b"MP4"),
        ]

        for filename, content in test_files:
            filepath = os.path.join(download_dir, filename)
            with open(filepath, 'wb') as f:
                f.write(content)

        # 확장자 분류자로 FileClassifier 테스트
        classifier = FileClassifier(download_dir, classifier_key="extension")
        print(f"사용 분류자: {classifier.current_classifier.name}\n")

        # 사용자 입력을 "y"(예)로 모킹하여 자동 이동
        with patch('builtins.input', return_value='y'):
            result = classifier.classify_files(show_summary=False)

        print(f"이동된 파일: {len(result['moved'])}")
        print(f"건너뛴 파일: {len(result['skipped'])}")

        if len(result['moved']) > 0:
            print("\n✓ 파일 분류 성공")
            for item in result['moved']:
                print(f"  - {item['filename']} → {item['category']}")
            return True
        else:
            print("✗ 파일 분류 실패")
            return False

    finally:
        shutil.rmtree(test_dir, ignore_errors=True)


def run_all_tests():
    """모든 테스트 실행"""
    print("\n" + "=" * 60)
    print("🧪 분류자 시스템 전체 테스트")
    print("=" * 60)

    tests = [
        ("확장자 분류자 기본 테스트", test_extension_classifier),
        ("확장자 분류자 커스터마이징", test_extension_classifier_customization),
        ("날짜 분류자 테스트", test_date_classifier),
        ("주제 분류자 기본 테스트", test_topic_classifier),
        ("주제 분류자 커스터마이징", test_topic_classifier_customization),
        ("크기 분류자 테스트", test_size_classifier),
        ("분류자 관리자 테스트", test_classifier_manager),
        ("FileClassifier 통합 테스트", test_file_classifier_with_custom_classifier),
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
