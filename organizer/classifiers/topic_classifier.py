"""
주제 기반 파일 분류자
파일 이름, 확장자, 내용 등의 특성으로 의미있는 주제별로 분류합니다.
사용자가 커스텀 규칙을 정의할 수 있습니다.
"""

import os
import re
from typing import Dict, Optional, List, Callable
from .base_classifier import BaseClassifier


class TopicClassifier(BaseClassifier):
    """주제/맥락 기반 파일 분류"""

    def __init__(self, custom_rules: Dict[str, List[str]] = None):
        """
        Args:
            custom_rules: {주제: [정규표현식 패턴 리스트]}
                         예: {"업무": ["회의", "보고서", "프로젝트"], "개인": ["일기", "사진"]}
        """
        super().__init__(
            name="주제별 분류",
            description="파일 이름과 패턴을 기반으로 의미있는 주제별로 분류합니다. 사용자가 규칙을 정의할 수 있습니다."
        )
        self.rules: Dict[str, List[str]] = custom_rules or self._default_rules()

    def _default_rules(self) -> Dict[str, List[str]]:
        """기본 주제 분류 규칙"""
        return {
            "업무": [
                r"회의",
                r"보고서",
                r"proposal",
                r"contract",
                r"invoice",
                r"계약",
                r"송장",
                r"pdf.*보고",
                r"(monthly|weekly|daily).*report"
            ],
            "학습": [
                r"lecture",
                r"course",
                r"tutorial",
                r"강의",
                r"교육",
                r"수업",
                r"exam",
                r"시험"
            ],
            "창작": [
                r"design",
                r"artwork",
                r"psd$",
                r"ai$",
                r"sketch",
                r"figma",
                r"디자인"
            ],
            "미디어": [
                r"(mp4|mkv|mov|avi)$",
                r"(mp3|wav|flac)$",
                r"podcast",
                r"music",
                r"동영상"
            ],
            "데이터": [
                r"(xlsx|csv|json|sql)$",
                r"dataset",
                r"database",
                r"analytics",
                r"data.*analysis",
                r"통계",
                r"데이터"
            ],
            "개발": [
                r"(py|js|java|cpp|c$)$",
                r"code",
                r"source",
                r"repo",
                r"github",
                r"git",
                r"소스"
            ],
            "개인": [
                r"personal",
                r"private",
                r"diary",
                r"journal",
                r"family",
                r"여행",
                r"사진",
                r"personal_"
            ]
        }

    def classify_file(self, filepath: str) -> Optional[str]:
        """파일 이름을 기준으로 주제 분류"""
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        filename_lower = filename.lower()

        # 각 규칙을 확인
        for topic, patterns in self.rules.items():
            for pattern in patterns:
                try:
                    if re.search(pattern, filename_lower, re.IGNORECASE):
                        return topic
                except re.error:
                    continue

        # 일치하는 규칙 없음
        return "기타"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 주제 반환"""
        result = {}
        for topic, patterns in self.rules.items():
            patterns_str = ", ".join(patterns[:2])
            if len(patterns) > 2:
                patterns_str += f", ... ({len(patterns)}개)"
            result[topic] = f"패턴: {patterns_str}"

        return result

    def add_topic(self, topic: str, patterns: List[str]):
        """새로운 주제 추가"""
        if topic in self.rules:
            raise ValueError(f"이미 존재하는 주제: {topic}")

        self.rules[topic] = patterns

    def add_pattern_to_topic(self, topic: str, pattern: str):
        """기존 주제에 패턴 추가"""
        if topic not in self.rules:
            raise ValueError(f"존재하지 않는 주제: {topic}")

        if pattern not in self.rules[topic]:
            self.rules[topic].append(pattern)

    def remove_pattern_from_topic(self, topic: str, pattern: str):
        """주제에서 패턴 제거"""
        if topic not in self.rules:
            raise ValueError(f"존재하지 않는 주제: {topic}")

        if pattern in self.rules[topic]:
            self.rules[topic].remove(pattern)

    def remove_topic(self, topic: str):
        """주제 전체 제거"""
        if topic in self.rules:
            del self.rules[topic]

    def list_patterns_for_topic(self, topic: str) -> List[str]:
        """특정 주제의 모든 패턴 반환"""
        return self.rules.get(topic, [])
