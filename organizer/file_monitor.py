"""
파일 모니터링 모듈
watchdog를 사용해 실시간으로 새로운 파일 감지 및 자동 분류
"""

import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from .config import DOWNLOADS_FOLDER
from .utils import is_system_file, get_file_category
from .file_classifier import FileClassifier


class DownloadHandler(FileSystemEventHandler):
    """다운로드 폴더 변경 감지"""

    def __init__(self, auto_classify: bool = True):
        self.auto_classify = auto_classify
        self.classified_files = set()
        self.classifier = FileClassifier()

    def on_created(self, event):
        """새 파일이 생성되었을 때"""
        if event.is_directory:
            return

        filepath = event.src_path
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if is_system_file(filename):
            return

        # 이미 분류한 파일 제외
        if filepath in self.classified_files:
            return

        # 파일이 완전히 다운로드될 때까지 잠시 대기
        time.sleep(0.5)

        # 파일이 아니면 무시
        if not os.path.isfile(filepath):
            return

        print(f"\n✨ 새 파일 감지: {filename}")

        if self.auto_classify:
            self._auto_classify_file(filepath)
        else:
            category = get_file_category(filename)
            print(f"   추천 카테고리: {category}")

        self.classified_files.add(filepath)

    def _auto_classify_file(self, filepath: str) -> bool:
        """파일 자동 분류"""
        filename = os.path.basename(filepath)
        category = get_file_category(filename)

        if category == "Others":
            return False  # Others 폴더로는 자동 이동 안 함

        try:
            category_folder = os.path.join(self.classifier.downloads_folder, category)
            if not os.path.exists(category_folder):
                os.makedirs(category_folder, exist_ok=True)

            destination = os.path.join(category_folder, filename)

            # 중복 파일명 처리
            if os.path.exists(destination):
                destination = self.classifier._get_unique_filename(destination)

            import shutil
            shutil.move(filepath, destination)

            from .config import FILE_CATEGORIES
            emoji = FILE_CATEGORIES[category]["emoji"]
            print(f"   → {emoji} {category}로 자동 분류 완료")
            return True

        except Exception as e:
            print(f"   ✗ 자동 분류 실패: {e}")
            return False


class FileMonitor:
    """파일 모니터링 관리"""

    def __init__(self, downloads_folder: str = DOWNLOADS_FOLDER, auto_classify: bool = True):
        self.downloads_folder = downloads_folder
        self.auto_classify = auto_classify
        self.observer = None

    def start_monitoring(self) -> None:
        """모니터링 시작"""
        print("\n" + "=" * 60)
        print("👁️  파일 모니터링 시작")
        print("=" * 60)
        print(f"감시 폴더: {self.downloads_folder}")
        print(f"자동 분류: {'활성화' if self.auto_classify else '비활성화'}")
        print("\nCtrl+C를 눌러 모니터링을 중지할 수 있습니다.\n")

        event_handler = DownloadHandler(auto_classify=self.auto_classify)
        self.observer = Observer()
        self.observer.schedule(event_handler, self.downloads_folder, recursive=False)
        self.observer.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop_monitoring()

    def stop_monitoring(self) -> None:
        """모니터링 중지"""
        if self.observer:
            self.observer.stop()
            self.observer.join()
            print("\n✓ 모니터링 중지됨")
