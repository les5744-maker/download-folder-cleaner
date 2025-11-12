#!/usr/bin/env python3
"""
다운로드 폴더 자동 정리 프로그램
메인 프로그램 진입점
"""

import sys
import os

# 필수 라이브러리 설치 확인
try:
    from watchdog.observers import Observer
except ImportError:
    print("필수 라이브러리를 설치하고 있습니다...\n")
    import setup
    setup.install_requirements()

from organizer.config import DOWNLOADS_FOLDER
from organizer.file_classifier import FileClassifier
from organizer.old_file_cleaner import OldFileCleaner
from organizer.duplicate_detector import DuplicateDetector
from organizer.file_monitor import FileMonitor
from organizer.classifier_manager import ClassifierManager


def clear_screen():
    """화면 초기화"""
    os.system("cls" if os.name == "nt" else "clear")


def display_menu():
    """메인 메뉴 표시"""
    # 현재 분류자 확인
    classifier_manager = ClassifierManager(DOWNLOADS_FOLDER)
    current_classifier = classifier_manager.get_current_classifier()

    print("\n" + "=" * 60)
    print("📁 다운로드 폴더 자동 정리 프로그램")
    print("=" * 60)
    print(f"폴더: {DOWNLOADS_FOLDER}")
    print(f"현재 분류 방식: {current_classifier.name}\n")
    print("선택 메뉴:")
    print("  1️⃣  파일 분류 (현재 분류 방식 사용)")
    print("  2️⃣  분류 방식 변경 / 커스터마이징")
    print("  3️⃣  오래된 파일 정리 (90일 이상 수정 안 된 파일)")
    print("  4️⃣  중복 파일 감지 (파일명, 크기, 해시값 기반)")
    print("  5️⃣  실시간 모니터링 (새 파일 자동 분류)")
    print("  6️⃣  전체 작업 실행 (1, 3, 4 순서로 실행)")
    print("  7️⃣  종료")
    print("\n" + "-" * 60)


def run_file_classification():
    """파일 분류 실행"""
    classifier = FileClassifier(DOWNLOADS_FOLDER)
    classifier.classify_files(show_summary=True)
    input("\n엔터를 눌러 메뉴로 돌아가기...")


def run_classifier_management():
    """분류자 관리 메뉴"""
    manager = ClassifierManager(DOWNLOADS_FOLDER)

    while True:
        clear_screen()
        print("\n" + "=" * 60)
        print("⚙️  분류 방식 관리")
        print("=" * 60)

        classifiers = manager.list_classifiers()
        print("\n현재 등록된 분류 방식:")
        for i, (key, info) in enumerate(classifiers.items(), 1):
            current = " ✓" if manager.get_current_classifier().name == info["name"] else ""
            print(f"  {i}. {info['name']}{current}")
            print(f"     설명: {info['description']}")

        print("\n" + "-" * 60)
        print("메뉴:")
        print("  1. 분류 방식 선택")
        print("  2. 분류 방식 커스터마이징")
        print("  3. 돌아가기")
        print()

        choice = input("선택: ").strip()

        if choice == "1":
            _select_classifier(manager)
        elif choice == "2":
            _customize_classifier(manager)
        elif choice == "3":
            break
        else:
            print("\n✗ 유효하지 않은 선택입니다.")
            input("엔터를 눌러 계속...")


def _select_classifier(manager):
    """분류자 선택"""
    clear_screen()
    print("\n" + "=" * 60)
    print("분류 방식 선택")
    print("=" * 60)

    classifiers = manager.list_classifiers()
    keys = list(classifiers.keys())

    for i, (key, info) in enumerate(classifiers.items(), 1):
        print(f"  {i}. {info['name']}")

    print()
    try:
        choice = int(input("선택 (숫자): ").strip())
        if 1 <= choice <= len(keys):
            selected_key = keys[choice - 1]
            manager.set_current_classifier(selected_key)
            print(f"\n✓ '{classifiers[selected_key]['name']}'로 변경되었습니다.")
        else:
            print("\n✗ 유효하지 않은 선택입니다.")
    except ValueError:
        print("\n✗ 숫자를 입력해주세요.")

    input("엔터를 눌러 계속...")


def _customize_classifier(manager):
    """분류자 커스터마이징"""
    clear_screen()
    print("\n" + "=" * 60)
    print("분류 방식 커스터마이징")
    print("=" * 60)

    current = manager.get_current_classifier()
    print(f"\n현재 분류 방식: {current.name}")
    print(f"설명: {current.description}")

    print("\n" + "-" * 60)
    print("커스터마이징 옵션:")

    # 확장자 분류 커스터마이징
    if current.name == "확장자별 분류":
        _customize_extension_classifier(current)

    # 날짜 분류 커스터마이징
    elif "날짜별" in current.name:
        print("현재 분류 방식을 변경하려면 분류 방식 선택에서 다른 날짜 분류를 선택해주세요.")

    # 주제 분류 커스터마이징
    elif "주제별" in current.name:
        _customize_topic_classifier(current)

    # 크기 분류 커스터마이징
    elif "파일 크기별" in current.name:
        _customize_size_classifier(current)

    else:
        print("이 분류 방식은 커스터마이징을 지원하지 않습니다.")

    input("\n엔터를 눌러 계속...")


def _customize_extension_classifier(classifier):
    """확장자 분류 커스터마이징"""
    print("\n1. 새로운 확장자 추가")
    print("2. 기존 확장자 제거")
    print("3. 새로운 카테고리 추가")

    choice = input("\n선택: ").strip()

    if choice == "1":
        category = input("카테고리명 (예: Documents): ").strip()
        extension = input("확장자 (예: .docx 또는 docx): ").strip()
        try:
            classifier.add_extension(category, extension)
            print(f"✓ '{extension}'을(를) '{category}' 카테고리에 추가했습니다.")
        except ValueError as e:
            print(f"✗ {e}")

    elif choice == "2":
        category = input("카테고리명: ").strip()
        extension = input("확장자 (예: .docx 또는 docx): ").strip()
        try:
            classifier.remove_extension(category, extension)
            print(f"✓ '{extension}'을(를) '{category}' 카테고리에서 제거했습니다.")
        except ValueError as e:
            print(f"✗ {e}")

    elif choice == "3":
        category = input("새 카테고리명: ").strip()
        extensions_str = input("확장자들 (쉼표로 구분, 예: .txt,.md,.doc): ").strip()
        emoji = input("이모지 (선택사항, 예: 📝): ").strip() or "📁"
        try:
            extensions = [ext.strip() for ext in extensions_str.split(",")]
            classifier.add_category(category, extensions, emoji)
            print(f"✓ '{category}' 카테고리를 추가했습니다.")
        except ValueError as e:
            print(f"✗ {e}")


def _customize_topic_classifier(classifier):
    """주제 분류 커스터마이징"""
    print("\n현재 주제별 분류 규칙:")
    for topic, patterns in classifier.rules.items():
        print(f"  {topic}: {len(patterns)}개 패턴")

    print("\n1. 새로운 주제 추가")
    print("2. 주제에 패턴 추가")
    print("3. 기존 주제 확인")

    choice = input("\n선택: ").strip()

    if choice == "1":
        topic = input("새 주제명 (예: 📧 이메일): ").strip()
        patterns_str = input("패턴들 (쉼표로 구분): ").strip()
        try:
            patterns = [p.strip() for p in patterns_str.split(",")]
            classifier.add_topic(topic, patterns)
            print(f"✓ '{topic}' 주제를 추가했습니다.")
        except ValueError as e:
            print(f"✗ {e}")

    elif choice == "2":
        topic = input("주제명: ").strip()
        pattern = input("추가할 패턴: ").strip()
        try:
            classifier.add_pattern_to_topic(topic, pattern)
            print(f"✓ 패턴을 '{topic}'에 추가했습니다.")
        except ValueError as e:
            print(f"✗ {e}")

    elif choice == "3":
        topic = input("주제명: ").strip()
        patterns = classifier.list_patterns_for_topic(topic)
        if patterns:
            print(f"\n'{topic}' 패턴 목록:")
            for i, pattern in enumerate(patterns, 1):
                print(f"  {i}. {pattern}")
        else:
            print(f"✗ 해당 주제가 없습니다.")


def _customize_size_classifier(classifier):
    """크기 분류 커스터마이징"""
    print("\n현재 크기 범위:")
    for category, (min_size, max_size) in classifier.size_ranges.items():
        min_str = classifier._format_size(min_size)
        if max_size == float('inf'):
            max_str = "무제한"
        else:
            max_str = classifier._format_size(max_size)
        print(f"  {category}: {min_str} ~ {max_str}")

    print("\n1. 새로운 크기 범위 추가")
    print("2. 기존 범위 수정")

    choice = input("\n선택: ").strip()

    if choice == "1":
        category = input("범위명 (예: 매우 큼 (500MB-2GB)): ").strip()
        try:
            min_mb = float(input("최소 크기 (MB): ").strip())
            max_mb = float(input("최대 크기 (MB, 무제한은 0): ").strip())
            classifier.add_size_range(category, min_mb, max_mb)
            print(f"✓ '{category}' 범위를 추가했습니다.")
        except (ValueError, Exception) as e:
            print(f"✗ {e}")

    elif choice == "2":
        category = input("범위명: ").strip()
        try:
            min_mb = float(input("새로운 최소 크기 (MB): ").strip())
            max_mb = float(input("새로운 최대 크기 (MB): ").strip())
            classifier.modify_size_range(category, min_mb, max_mb)
            print(f"✓ '{category}' 범위를 수정했습니다.")
        except (ValueError, Exception) as e:
            print(f"✗ {e}")


def run_old_file_cleaning():
    """오래된 파일 정리 실행"""
    cleaner = OldFileCleaner(DOWNLOADS_FOLDER)
    cleaner.clean_old_files(show_summary=True)
    input("\n엔터를 눌러 메뉴로 돌아가기...")


def run_duplicate_detection():
    """중복 파일 감지 실행"""
    detector = DuplicateDetector(DOWNLOADS_FOLDER)
    detector.find_duplicates(show_summary=True)
    input("\n엔터를 눌러 메뉴로 돌아가기...")


def run_file_monitoring():
    """파일 모니터링 실행"""
    monitor = FileMonitor(DOWNLOADS_FOLDER, auto_classify=True)
    monitor.start_monitoring()


def run_all_tasks():
    """전체 작업 실행"""
    print("\n" + "=" * 60)
    print("🔄 전체 작업 실행")
    print("=" * 60)
    print("다음 순서로 작업을 진행합니다:")
    print("  1. 파일 분류")
    print("  2. 오래된 파일 정리")
    print("  3. 중복 파일 감지")
    print()

    # 1. 파일 분류
    print("=" * 60)
    print("[1/3] 파일 분류 시작...")
    print("=" * 60)
    classifier = FileClassifier(DOWNLOADS_FOLDER)
    classifier.classify_files(show_summary=True)

    # 2. 오래된 파일 정리
    print("=" * 60)
    print("[2/3] 오래된 파일 정리 시작...")
    print("=" * 60)
    cleaner = OldFileCleaner(DOWNLOADS_FOLDER)
    cleaner.clean_old_files(show_summary=True)

    # 3. 중복 파일 감지
    print("=" * 60)
    print("[3/3] 중복 파일 감지 시작...")
    print("=" * 60)
    detector = DuplicateDetector(DOWNLOADS_FOLDER)
    detector.find_duplicates(show_summary=True)

    print("=" * 60)
    print("✓ 모든 작업이 완료되었습니다!")
    print("=" * 60)
    input("\n엔터를 눌러 메뉴로 돌아가기...")


def main():
    """메인 함수"""
    try:
        while True:
            clear_screen()
            display_menu()

            choice = input("선택: ").strip()

            if choice == "1":
                clear_screen()
                run_file_classification()
            elif choice == "2":
                clear_screen()
                run_classifier_management()
            elif choice == "3":
                clear_screen()
                run_old_file_cleaning()
            elif choice == "4":
                clear_screen()
                run_duplicate_detection()
            elif choice == "5":
                clear_screen()
                run_file_monitoring()
            elif choice == "6":
                clear_screen()
                run_all_tasks()
            elif choice == "7":
                print("\n프로그램을 종료합니다. 👋\n")
                sys.exit(0)
            else:
                print("\n✗ 유효하지 않은 선택입니다. 다시 시도해주세요.")
                input("엔터를 눌러 계속...")

    except KeyboardInterrupt:
        print("\n\n프로그램을 중단했습니다. 👋\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ 오류 발생: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
