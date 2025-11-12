"""
플러그인 기반 분류자(Classifier) 시스템
사용자가 자신만의 분류 방식을 정의할 수 있습니다.
"""

from .base_classifier import BaseClassifier
from .extension_classifier import ExtensionClassifier
from .date_classifier import DateClassifier
from .topic_classifier import TopicClassifier
from .size_classifier import SizeClassifier
from .installer_and_date_classifier import InstallerAndDateClassifier

__all__ = [
    'BaseClassifier',
    'ExtensionClassifier',
    'DateClassifier',
    'TopicClassifier',
    'SizeClassifier',
    'InstallerAndDateClassifier',
]
