"""
분류자 관리자
여러 분류자를 관리하고, 플러그인 로드, 선택, 저장 등을 처리합니다.
"""

import os
import json
import importlib.util
from pathlib import Path
from typing import Dict, List, Optional
from .classifiers import (
    BaseClassifier,
    ExtensionClassifier,
    DateClassifier,
    TopicClassifier,
    SizeClassifier,
    InstallerAndDateClassifier
)


class ClassifierManager:
    """분류자 관리 및 플러그인 시스템"""

    def __init__(self, downloads_folder: str):
        """
        Args:
            downloads_folder: 다운로드 폴더 경로
        """
        self.downloads_folder = downloads_folder
        self.classifiers: Dict[str, BaseClassifier] = {}
        self.current_classifier: Optional[BaseClassifier] = None
        self.classifiers_dir = os.path.join(downloads_folder, ".classifiers")
        self.config_file = os.path.join(downloads_folder, ".classifier_config.json")

        self._init_default_classifiers()
        self._load_saved_config()

    def _init_default_classifiers(self):
        """기본 분류자 초기화"""
        self.register_classifier("extension", ExtensionClassifier())
        self.register_classifier("date_month", DateClassifier("month"))
        self.register_classifier("date_year", DateClassifier("year"))
        self.register_classifier("date_age", DateClassifier("age"))
        self.register_classifier("date_quarter", DateClassifier("quarter"))
        self.register_classifier("topic", TopicClassifier())
        self.register_classifier("size", SizeClassifier())
        self.register_classifier("installer_date", InstallerAndDateClassifier())

        # 확장자 분류를 기본값으로 설정
        self.current_classifier = self.classifiers["extension"]

    def register_classifier(self, key: str, classifier: BaseClassifier):
        """분류자 등록"""
        if not isinstance(classifier, BaseClassifier):
            raise TypeError(f"분류자는 BaseClassifier를 상속해야 합니다")

        self.classifiers[key] = classifier

    def get_classifier(self, key: str) -> Optional[BaseClassifier]:
        """분류자 가져오기"""
        return self.classifiers.get(key)

    def set_current_classifier(self, key: str) -> bool:
        """현재 사용할 분류자 설정"""
        if key in self.classifiers:
            self.current_classifier = self.classifiers[key]
            self._save_config()
            return True
        return False

    def get_current_classifier(self) -> BaseClassifier:
        """현재 분류자 반환"""
        return self.current_classifier

    def list_classifiers(self) -> Dict[str, Dict]:
        """모든 분류자 목록 반환"""
        result = {}
        for key, classifier in self.classifiers.items():
            result[key] = classifier.get_info()
        return result

    def load_custom_classifier(self, plugin_path: str, class_name: str) -> bool:
        """
        외부 파이썬 파일에서 커스텀 분류자 로드

        Args:
            plugin_path: 플러그인 파이썬 파일 경로
            class_name: 로드할 클래스 이름

        Returns:
            성공 여부
        """
        try:
            # 파이썬 파일 로드
            spec = importlib.util.spec_from_file_location("custom_classifier", plugin_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            # 클래스 가져오기
            if not hasattr(module, class_name):
                print(f"✗ 클래스 '{class_name}'를 찾을 수 없습니다.")
                return False

            classifier_class = getattr(module, class_name)

            # BaseClassifier 상속 확인
            if not issubclass(classifier_class, BaseClassifier):
                print(f"✗ {class_name}은(는) BaseClassifier를 상속하지 않습니다.")
                return False

            # 분류자 인스턴스 생성
            classifier = classifier_class()

            # 등록
            key = f"custom_{class_name}_{len(self.classifiers)}"
            self.register_classifier(key, classifier)

            print(f"✓ 커스텀 분류자 로드 완료: {classifier.name}")
            return True

        except Exception as e:
            print(f"✗ 분류자 로드 실패: {e}")
            return False

    def load_classifiers_from_directory(self, directory: str) -> List[str]:
        """
        디렉토리의 모든 플러그인 파일에서 분류자 로드

        Args:
            directory: 플러그인 파일들이 있는 디렉토리

        Returns:
            로드된 분류자 키 목록
        """
        loaded = []
        if not os.path.isdir(directory):
            return loaded

        for filename in os.listdir(directory):
            if filename.startswith("_") or not filename.endswith(".py"):
                continue

            filepath = os.path.join(directory, filename)
            # 파일명에서 클래스명 추측 (예: my_classifier.py -> MyClassifier)
            base_name = os.path.splitext(filename)[0]
            class_name = "".join(word.capitalize() for word in base_name.split("_"))

            if self.load_custom_classifier(filepath, class_name):
                loaded.append(f"custom_{class_name}")

        return loaded

    def _save_config(self):
        """현재 분류자 설정 저장"""
        try:
            # 현재 분류자의 키 찾기
            current_key = None
            for key, classifier in self.classifiers.items():
                if classifier is self.current_classifier:
                    current_key = key
                    break

            config = {
                "current_classifier": current_key,
                "classifiers": list(self.classifiers.keys())
            }

            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)

        except Exception as e:
            print(f"⚠️  설정 저장 실패: {e}")

    def _load_saved_config(self):
        """저장된 분류자 설정 로드"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)

                current_key = config.get("current_classifier", "extension")
                if current_key in self.classifiers:
                    self.current_classifier = self.classifiers[current_key]

        except Exception as e:
            print(f"⚠️  설정 로드 실패: {e}")

    def export_classifier_config(self, filepath: str) -> bool:
        """현재 분류자 설정을 파일로 내보내기"""
        try:
            current_key = None
            for key, classifier in self.classifiers.items():
                if classifier is self.current_classifier:
                    current_key = key
                    break

            config = {
                "classifier_key": current_key,
                "classifier_info": self.current_classifier.get_info()
            }

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)

            return True

        except Exception as e:
            print(f"✗ 내보내기 실패: {e}")
            return False

    def reset_to_default(self):
        """기본 분류자로 리셋"""
        self.classifiers.clear()
        self._init_default_classifiers()
        self._save_config()
