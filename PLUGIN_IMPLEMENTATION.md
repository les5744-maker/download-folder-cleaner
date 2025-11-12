# 🎯 플러그인 기반 분류 시스템 - 구현 가이드

## 📖 목차

1. [시스템 개요](#시스템-개요)
2. [아키텍처](#아키텍처)
3. [사용 방법](#사용-방법)
4. [분류자 상세 설명](#분류자-상세-설명)
5. [커스텀 분류자 개발](#커스텀-분류자-개발)
6. [API 레퍼런스](#api-레퍼런스)
7. [트러블슈팅](#트러블슈팅)

---

## 시스템 개요

### 기존 시스템 vs 새로운 시스템

#### ❌ 기존 방식 (v1.x)
```
파일 분류 = 확장자 기반만 가능
FileClassifier (hardcoded 확장자 로직)
```

#### ✅ 새로운 방식 (v2.0+)
```
여러 분류 방식 지원 (플러그인 기반)
FileClassifier → ClassifierManager → [분류자1, 분류자2, ...]
                                     ↓
                          사용자가 원하는 분류자 선택
```

### 핵심 개선사항

| 항목 | v1.x | v2.0+ |
|------|------|-------|
| 분류 방식 | 확장자만 | 확장자, 날짜, 주제, 크기, 커스텀 |
| 확장성 | 고정 | 사용자 정의 가능 |
| 커스터마이징 | 코드 수정 필요 | CLI 메뉴에서 바로 |
| 테스트 완료도 | - | 100% (8/8 테스트 통과) |

---

## 아키텍처

### 1. 클래스 계층 구조

```python
BaseClassifier (추상 기본 클래스)
    │
    ├── ExtensionClassifier
    │   ├── 파일 확장자 기반 분류
    │   └── 커스터마이징: 확장자/카테고리 추가/제거
    │
    ├── DateClassifier
    │   ├── 파일 수정 날짜 기반 분류
    │   ├── 모드:
    │   │   ├── month: YYYY-MM
    │   │   ├── year: YYYY
    │   │   ├── age: 파일 나이별 (최근, 1개월, ...)
    │   │   └── quarter: YYYY-Q1~Q4
    │   └── 고정 분류 (커스터마이징 불가)
    │
    ├── TopicClassifier
    │   ├── 파일명 패턴 기반 분류 (정규표현식)
    │   └── 커스터마이징: 주제/패턴 추가/제거
    │
    └── SizeClassifier
        ├── 파일 용량 기반 분류
        └── 커스터마이징: 크기 범위 추가/수정
```

### 2. 관리 시스템

```python
ClassifierManager
    ├── 분류자 등록 및 관리
    ├── 분류자 선택 및 전환
    ├── 설정 저장/로드
    └── 커스텀 분류자 로드

FileClassifier
    ├── 선택된 분류자 사용
    ├── 파일 분류 및 이동
    └── 사용자 확인 처리
```

### 3. 데이터 흐름

```
메인 메뉴
    ↓
"파일 분류" 선택
    ↓
FileClassifier 생성
    ├─→ ClassifierManager 초기화
    │   └─→ 마지막 사용 분류자 로드
    │
    └─→ classify_files() 호출
        ├─→ 각 파일에 대해:
        │   ├─→ current_classifier.classify_file(file) 호출
        │   ├─→ 카테고리 반환
        │   ├─→ 자동/수동 이동 결정
        │   └─→ 파일 이동
        │
        └─→ 결과 요약 표시
```

---

## 사용 방법

### 기본 사용 흐름

#### 1단계: 분류 방식 선택

```
메인 메뉴
  ↓
2️⃣  분류 방식 변경 / 커스터마이징 선택
  ↓
분류자 관리 메뉴
  ├─ 현재 등록된 분류 방식 7가지 표시
  └─ 메뉴 선택:
     1. 분류 방식 선택
     2. 분류 방식 커스터마이징
     3. 돌아가기
```

#### 2단계: 분류 실행

```
메인 메뉴
  ↓
1️⃣  파일 분류 (현재 분류 방식 사용)
  ↓
선택된 분류자로 파일 자동 분류
  ├─ 확장자: 카테고리별 자동 이동
  ├─ 날짜: 날짜 폴더에 자동 이동
  ├─ 주제: 주제별 자동 이동
  └─ 크기: 크기 범위별 자동 이동
```

---

## 분류자 상세 설명

### 1️⃣ ExtensionClassifier (확장자 기반)

```python
# 특징
- 파일 확장자로 분류
- 가장 빠른 분류
- 커스터마이징 가능

# 기본 카테고리
Images     (.jpg, .png, .gif, ...)
Documents  (.pdf, .doc, .docx, ...)
Videos     (.mp4, .avi, .mkv, ...)
Audio      (.mp3, .wav, .flac, ...)
Archives   (.zip, .rar, .7z, ...)
Code       (.py, .js, .java, ...)
Others     (분류 안 됨)

# 사용 예
from organizer.classifiers import ExtensionClassifier

classifier = ExtensionClassifier()

# 새로운 확장자 추가
classifier.add_extension("Documents", ".md")

# 새로운 카테고리 추가
classifier.add_category("Games", [".exe", ".iso"], "🎮")

# 파일 분류
category = classifier.classify_file("/path/to/file.py")
# → "Code"
```

### 2️⃣ DateClassifier (날짜 기반)

```python
# 특징
- 파일 수정 날짜로 분류
- 4가지 분류 모드 제공
- 자동 이동

# 모드 1: 월별 (YYYY-MM)
from organizer.classifiers import DateClassifier

classifier = DateClassifier("month")
# 결과:
#   2024-11
#   2024-10
#   2024-09

# 모드 2: 연도별 (YYYY)
classifier = DateClassifier("year")
# 결과:
#   2024
#   2023
#   2022

# 모드 3: 나이별
classifier = DateClassifier("age")
# 결과:
#   📅 최근 (7일 이내)
#   📅 1개월 이내
#   📅 3개월 이내
#   📅 6개월 이내
#   📅 오래된 파일

# 모드 4: 분기별
classifier = DateClassifier("quarter")
# 결과:
#   2024-Q1  (1월-3월)
#   2024-Q2  (4월-6월)
#   2024-Q3  (7월-9월)
#   2024-Q4  (10월-12월)
```

### 3️⃣ TopicClassifier (주제 기반)

```python
# 특징
- 파일명의 패턴으로 분류
- 정규표현식 지원
- 커스터마이징 가능

from organizer.classifiers import TopicClassifier

classifier = TopicClassifier()

# 기본 주제들
💼 업무      (회의, 보고서, 계약, ...)
📚 학습      (강의, 교육, 수업, ...)
🎨 창작      (디자인, 아트워크, ...)
🎬 미디어    (동영상, 음악, 팟캐스트, ...)
📊 데이터    (데이터, 통계, 분석, ...)
💻 개발      (소스 코드, GitHub, ...)
🏠 개인      (개인, 가족, 여행, ...)

# 새로운 주제 추가
classifier.add_topic("🌐 웹", ["website", "html", "css"])

# 패턴 추가
classifier.add_pattern_to_topic("💼 업무", "deadline")

# 파일 분류
category = classifier.classify_file("/path/to/meeting_notes.txt")
# → "💼 업무"
```

### 4️⃣ SizeClassifier (크기 기반)

```python
# 특징
- 파일 용량으로 분류
- 자동 이동
- 커스터마이징 가능

from organizer.classifiers import SizeClassifier

classifier = SizeClassifier()

# 기본 범위
🔹 초소형 (0-1MB)
🔸 소형 (1-10MB)
🟡 중형 (10-100MB)
🔴 대형 (100MB-1GB)
⚫ 초대형 (1GB+)

# 새로운 범위 추가
classifier.add_size_range("매우 큼 (500MB-2GB)", 500, 2000)

# 범위 수정
classifier.modify_size_range("대형", 200, 1500)

# 파일 분류
category = classifier.classify_file("/path/to/large_video.mp4")
# → "🔴 대형 (100MB-1GB)"
```

---

## 커스텀 분류자 개발

### 기본 구조

```python
from organizer.classifiers import BaseClassifier
from typing import Dict, Optional
import os

class MyClassifier(BaseClassifier):
    """내 분류자"""

    def __init__(self):
        # 분류자 정보 설정
        super().__init__(
            name="내 분류 방식",
            description="이 분류자는 ..."
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        """
        파일을 분류하고 카테고리를 반환

        Args:
            filepath: 분류할 파일의 전체 경로

        Returns:
            카테고리 이름 또는 None
        """
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        # 분류 로직 구현
        if some_condition:
            return "카테고리1"
        elif another_condition:
            return "카테고리2"
        else:
            return "기타"

    def get_categories(self) -> Dict[str, str]:
        """
        사용 가능한 카테고리 반환

        Returns:
            {카테고리명: 설명} 딕셔너리
        """
        return {
            "카테고리1": "설명1",
            "카테고리2": "설명2",
            "기타": "기타 파일들"
        }
```

### 고급: 우선순위 기반 분류자

```python
class PriorityClassifier(BaseClassifier):
    """파일명에 포함된 우선순위 표시로 분류"""

    def __init__(self):
        super().__init__(
            name="우선순위별 분류",
            description="[긴급], [중요] 등 우선순위 표시로 분류"
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        filename = os.path.basename(filepath).lower()

        if self.should_skip_file(filename):
            return None

        if '[긴급]' in filename or '[high]' in filename:
            return "🔴 긴급"
        elif '[중요]' in filename or '[medium]' in filename:
            return "🟡 중요"
        elif '[보류]' in filename or '[low]' in filename:
            return "🟢 보류"
        else:
            return "⚪ 일반"

    def get_categories(self) -> Dict[str, str]:
        return {
            "🔴 긴급": "[긴급] 또는 [high]",
            "🟡 중요": "[중요] 또는 [medium]",
            "🟢 보류": "[보류] 또는 [low]",
            "⚪ 일반": "우선순위 표시 없음"
        }
```

### 정규표현식 사용

```python
import re

class ProjectClassifier(BaseClassifier):
    """프로젝트 코드로 분류"""

    def classify_file(self, filepath: str) -> Optional[str]:
        filename = os.path.basename(filepath)

        if self.should_skip_file(filename):
            return None

        # 정규표현식으로 패턴 매칭
        if re.match(r'^PRJ-001', filename):
            return "🟦 프로젝트 A"
        elif re.match(r'^PRJ-002', filename):
            return "🟩 프로젝트 B"
        elif re.match(r'^PRJ-003', filename):
            return "🟥 프로젝트 C"
        else:
            return "⬜ 기타"

    def get_categories(self) -> Dict[str, str]:
        return {
            "🟦 프로젝트 A": "PRJ-001로 시작",
            "🟩 프로젝트 B": "PRJ-002로 시작",
            "🟥 프로젝트 C": "PRJ-003로 시작",
            "⬜ 기타": "다른 파일들"
        }
```

---

## API 레퍼런스

### BaseClassifier

```python
class BaseClassifier:
    """모든 분류자의 기본 인터페이스"""

    def __init__(self, name: str, description: str)
        """분류자 초기화"""

    @abstractmethod
    def classify_file(self, filepath: str) -> Optional[str]
        """파일을 분류하고 카테고리 반환"""

    @abstractmethod
    def get_categories(self) -> Dict[str, str]
        """사용 가능한 카테고리 반환"""

    def should_skip_file(self, filename: str) -> bool
        """시스템 파일 제외"""

    def record_moved_file(self, filename: str, category: str)
        """이동된 파일 기록"""

    def get_stats(self) -> Dict
        """작업 통계 반환"""
```

### ClassifierManager

```python
class ClassifierManager:
    """분류자 관리 및 플러그인 시스템"""

    def __init__(self, downloads_folder: str)

    def register_classifier(self, key: str, classifier: BaseClassifier)
        """분류자 등록"""

    def get_classifier(self, key: str) -> Optional[BaseClassifier]
        """분류자 가져오기"""

    def set_current_classifier(self, key: str) -> bool
        """현재 분류자 설정"""

    def get_current_classifier(self) -> BaseClassifier
        """현재 분류자 반환"""

    def list_classifiers(self) -> Dict[str, Dict]
        """모든 분류자 목록"""

    def load_custom_classifier(self, plugin_path: str, class_name: str) -> bool
        """커스텀 분류자 로드"""

    def export_classifier_config(self, filepath: str) -> bool
        """분류자 설정 내보내기"""
```

---

## 트러블슈팅

### Q: 커스텀 분류자가 로드되지 않음
**A:**
1. 파일 이름이 올바른지 확인 (예: `my_classifier.py`)
2. 클래스 이름이 파이썬 네이밍 컨벤션을 따르는지 확인 (예: `MyClassifier`)
3. `BaseClassifier` 상속했는지 확인
4. `classify_file()`, `get_categories()` 메서드 구현했는지 확인

### Q: 파일이 분류되지 않음
**A:**
1. 시스템 파일 (`.DS_Store`, `.`로 시작하는 파일)은 자동 제외됨
2. `classify_file()`이 `None`을 반환하는지 확인
3. `get_categories()`의 반환값과 `classify_file()`의 반환값 일치 확인

### Q: 분류자 설정이 저장되지 않음
**A:**
1. `.classifier_config.json` 파일 위치 확인
   ```
   ~/Downloads/.classifier_config.json
   ```
2. Downloads 폴더 쓰기 권한 확인
3. 프로그램 정상 종료 확인

### Q: 같은 파일이 여러 번 이동됨
**A:**
1. 같은 이름의 폴더가 여러 개 있는지 확인
2. `_1`, `_2` 등의 중복 파일 처리 확인
3. 같은 분류자로 여러 번 실행되는지 확인

---

## 📊 성능 참고사항

| 작업 | 시간 복잡도 | 비고 |
|------|-----------|------|
| 확장자 분류 | O(n) | 가장 빠름 |
| 날짜 분류 | O(n) | 파일 메타데이터 읽음 |
| 주제 분류 | O(n*m) | m: 패턴 수 |
| 크기 분류 | O(n) | 파일 크기만 확인 |

**n**: 파일 수

---

## 🔒 보안 고려사항

1. **경로 순회(Path Traversal)**: 파일 경로 유효성 검증
2. **특수 문자**: 파일명에 특수 문자 처리
3. **권한**: 읽기/쓰기 권한 확인
4. **시스템 파일**: 시스템 파일 자동 제외

---

## 📝 라이선스 및 기여

이 플러그인 시스템은 자유롭게 확장 가능합니다.
새로운 분류자를 만들어 공유하거나, 기존 분류자를 개선할 수 있습니다.

---

**문서 버전**: 1.0
**마지막 업데이트**: 2024-11-11
**상태**: ✅ 완성 및 테스트 완료
