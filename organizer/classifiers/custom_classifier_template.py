"""
커스텀 분류자 템플릿

이 파일을 기반으로 자신만의 분류자를 만들 수 있습니다.
사용자가 정의한 분류 규칙에 따라 파일을 자동으로 분류합니다.

사용 방법:
  1. 이 파일을 복사하여 원하는 이름으로 저장합니다. (예: my_classifier.py)
  2. CustomClassifier 클래스를 상속하여 자신만의 분류자를 구현합니다.
  3. classify_file() 메서드를 구현하여 파일을 분류합니다.
  4. get_categories() 메서드를 구현하여 사용 가능한 카테고리를 반환합니다.
  5. 메인 프로그램에서 분류자를 로드합니다.
"""

from organizer.classifiers import BaseClassifier
from typing import Dict, Optional


class CustomClassifier(BaseClassifier):
    """커스텀 분류자 예제"""

    def __init__(self):
        super().__init__(
            name="내 커스텀 분류자",
            description="설명을 여기에 입력하세요."
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        """
        파일을 분류하고 카테고리 이름을 반환합니다.

        Args:
            filepath: 분류할 파일의 전체 경로

        Returns:
            카테고리 이름, 또는 None if 분류 불가
        """
        # 시스템 파일 제외
        if self.should_skip_file(os.path.basename(filepath)):
            return None

        # 여기에 분류 로직을 구현합니다
        # 예를 들어:
        # 1. 파일 이름 확인
        # 2. 파일 확장자 확인
        # 3. 파일 크기 확인
        # 4. 파일 내용 확인 (선택사항)
        # 등등

        # 예제: 파일 이름에 "report"가 포함되면 "리포트" 카테고리로 분류
        filename = os.path.basename(filepath).lower()
        if "report" in filename:
            return "📊 리포트"

        # 파일 이름에 "image"가 포함되면 "이미지" 카테고리로 분류
        if "image" in filename:
            return "🖼️ 이미지"

        # 기본값: "기타" 카테고리
        return "📁 기타"

    def get_categories(self) -> Dict[str, str]:
        """
        이 분류자가 사용하는 모든 카테고리를 반환합니다.

        Returns:
            {카테고리명: 설명} 형태의 딕셔너리
        """
        return {
            "📊 리포트": "report라는 단어가 포함된 파일",
            "🖼️ 이미지": "image라는 단어가 포함된 파일",
            "📁 기타": "다른 카테고리에 해당하지 않는 파일"
        }


# ============================================================================
# 고급 예제: 더 복잡한 분류자
# ============================================================================

class AdvancedCustomClassifier(BaseClassifier):
    """고급 커스텀 분류자 예제"""

    def __init__(self):
        super().__init__(
            name="고급 커스텀 분류자",
            description="정규표현식과 파일 속성을 사용한 고급 분류"
        )
        # 분류 규칙 정의
        self.rules = {
            "🎓 교육용": {
                "patterns": [r"course", r"lecture", r"tutorial", r"학습"],
                "extensions": [".pdf", ".doc", ".docx", ".txt"]
            },
            "💼 비즈니스": {
                "patterns": [r"contract", r"invoice", r"proposal", r"계약"],
                "extensions": [".pdf", ".doc", ".docx", ".xlsx"]
            },
            "🎨 디자인": {
                "patterns": [r"design", r"artwork"],
                "extensions": [".psd", ".ai", ".sketch", ".fig"]
            }
        }

    def classify_file(self, filepath: str) -> Optional[str]:
        import os
        import re

        filename = os.path.basename(filepath).lower()

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        # 각 규칙을 확인
        for category, rule in self.rules.items():
            # 파일 확장자 확인
            _, ext = os.path.splitext(filename)
            if ext.lower() not in rule["extensions"]:
                continue

            # 파일 이름 패턴 확인
            for pattern in rule["patterns"]:
                if re.search(pattern, filename, re.IGNORECASE):
                    return category

        return "📁 기타"

    def get_categories(self) -> Dict[str, str]:
        result = {}
        for category, rule in self.rules.items():
            patterns = ", ".join(rule["patterns"][:2])
            extensions = ", ".join(rule["extensions"][:2])
            result[category] = f"패턴: {patterns} | 확장자: {extensions}"
        return result


# ============================================================================
# 사용 방법
# ============================================================================

if __name__ == "__main__":
    import os

    # 커스텀 분류자 생성
    classifier = CustomClassifier()

    # 분류자 정보 확인
    print(f"분류자 이름: {classifier.name}")
    print(f"설명: {classifier.description}")
    print(f"카테고리: {classifier.get_categories()}")

    # 테스트 파일 분류
    test_files = [
        "/path/to/monthly_report.pdf",
        "/path/to/my_image.jpg",
        "/path/to/unknown_file.txt"
    ]

    for test_file in test_files:
        # 파일이 실제로 존재할 필요는 없습니다 (테스트용)
        # 실제 사용에서는 존재하는 파일 경로를 사용하세요
        pass

    print("\n분류자 로드 완료!")
    print("이제 메인 프로그램에서 이 분류자를 사용할 수 있습니다.")
