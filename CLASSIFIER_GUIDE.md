# 🎯 파일 분류자(Classifier) 커스터마이징 가이드

## 개요

이 프로그램은 **플러그인 기반 분류 시스템**을 지원합니다. 사용자가 자신만의 분류 규칙을 정의하고 커스터마이징할 수 있습니다.

## 📚 목차

1. [기본 분류자](#기본-분류자)
2. [분류자 선택 및 변경](#분류자-선택-및-변경)
3. [분류자 커스터마이징](#분류자-커스터마이징)
4. [커스텀 분류자 만들기](#커스텀-분류자-만들기)
5. [예제](#예제)

---

## 기본 분류자

프로그램에 포함된 기본 분류자들:

### 1️⃣ **확장자별 분류** (기본값)
- **설명**: 파일 확장자에 따라 미리 정의된 카테고리로 분류
- **사용 시기**: 표준적인 파일 정렬이 필요할 때
- **카테고리**:
  - 🖼️ Images (.jpg, .png, .gif, ...)
  - 📄 Documents (.pdf, .doc, .docx, ...)
  - 🎥 Videos (.mp4, .avi, .mkv, ...)
  - 🎵 Audio (.mp3, .wav, .flac, ...)
  - 📦 Archives (.zip, .rar, .7z, ...)
  - 💻 Code (.py, .js, .java, ...)
  - 📁 Others (기타)

**커스터마이징 가능**:
- ✅ 새로운 확장자 추가
- ✅ 기존 확장자 제거
- ✅ 새로운 카테고리 생성

---

### 2️⃣ **날짜별 분류**

파일의 생성/수정 날짜를 기준으로 분류합니다.

#### 모드 1: 월별 분류 (YYYY-MM)
```
2024-11
2024-10
2024-09
...
```

#### 모드 2: 연도별 분류
```
2024
2023
2022
```

#### 모드 3: 파일 나이별 분류
```
📅 최근 (7일 이내)
📅 1개월 이내
📅 3개월 이내
📅 6개월 이내
📅 오래된 파일
```

#### 모드 4: 분기별 분류 (Q1, Q2, Q3, Q4)
```
2024-Q1 (1월-3월)
2024-Q2 (4월-6월)
2024-Q3 (7월-9월)
2024-Q4 (10월-12월)
```

---

### 3️⃣ **주제별 분류** (패턴 기반)
- **설명**: 파일 이름의 패턴으로 의미있는 주제별로 분류
- **사용 시기**: 같은 맥락의 파일들을 그룹화할 때

기본 주제들:
```
💼 업무      (회의, 보고서, 계약, 송장, ...)
📚 학습      (강의, 교육, 수업, 시험, ...)
🎨 창작      (디자인, 아트워크, ...)
🎬 미디어    (동영상, 음악, 팟캐스트, ...)
📊 데이터    (데이터, 통계, 분석, ...)
💻 개발      (소스 코드, GitHub, ...)
🏠 개인      (개인, 가족, 여행, ...)
```

**커스터마이징 가능**:
- ✅ 새로운 주제 추가
- ✅ 기존 주제에 패턴 추가
- ✅ 패턴 제거

---

### 4️⃣ **파일 크기별 분류**
- **설명**: 파일 용량을 기준으로 분류
- **사용 시기**: 용량별로 파일을 관리할 때

기본 범위:
```
🔹 초소형 (0-1MB)
🔸 소형 (1-10MB)
🟡 중형 (10-100MB)
🔴 대형 (100MB-1GB)
⚫ 초대형 (1GB+)
```

**커스터마이징 가능**:
- ✅ 새로운 크기 범위 추가
- ✅ 기존 범위 수정/삭제

---

## 분류자 선택 및 변경

### 메인 메뉴에서 분류자 변경하기

```
메뉴:
  1️⃣  파일 분류 (현재 분류 방식 사용)
  2️⃣  분류 방식 변경 / 커스터마이징
  ...
```

**옵션 2 선택 → "분류 방식 선택" → 원하는 분류자 선택**

### 프로그램 재시작 시

마지막으로 선택한 분류자가 자동으로 로드됩니다. 설정은 다음 파일에 저장됩니다:

```
~/Downloads/.classifier_config.json
```

---

## 분류자 커스터마이징

### 1. 확장자별 분류 커스터마이징

#### 새로운 확장자 추가
```
메뉴 2 → 커스터마이징 → 1. 새로운 확장자 추가
카테고리명: Documents
확장자: .zip  (또는 zip)

결과: .zip 파일이 Documents 폴더로 이동
```

#### 새로운 카테고리 생성
```
메뉴 2 → 커스터마이징 → 3. 새로운 카테고리 추가
카테고리명: 게임
확장자들: .exe,.iso,.msi
이모지: 🎮

결과: 게임 관련 파일들이 게임 폴더로 이동
```

### 2. 주제별 분류 커스터마이징

#### 새로운 주제 추가
```
메뉴 2 → 커스터마이징 → 1. 새로운 주제 추가
주제명: 📧 이메일
패턴들: email,mail,message

결과: email, mail, message를 포함한 파일들이
     "📧 이메일" 폴더로 이동
```

#### 기존 주제에 패턴 추가
```
메뉴 2 → 커스터마이징 → 2. 주제에 패턴 추가
주제명: 💼 업무
추가할 패턴: 피드백

결과: "피드백"이 포함된 파일이 "💼 업무" 폴더로 이동
```

### 3. 크기별 분류 커스터마이징

#### 새로운 크기 범위 추가
```
메뉴 2 → 커스터마이징 → 1. 새로운 크기 범위 추가
범위명: 매우 큼 (500MB-2GB)
최소 크기 (MB): 500
최대 크기 (MB): 2000

결과: 500MB~2GB 범위의 파일이 새 폴더로 이동
```

---

## 커스텀 분류자 만들기

### Step 1: 분류자 파일 생성

`organizer/classifiers/` 디렉토리에 새로운 Python 파일을 만듭니다:

```bash
cp organizer/classifiers/custom_classifier_template.py \
   organizer/classifiers/my_classifier.py
```

### Step 2: 분류자 구현

`my_classifier.py` 파일을 수정합니다:

```python
from organizer.classifiers import BaseClassifier
from typing import Dict, Optional
import os

class MyClassifier(BaseClassifier):
    """내 분류자"""

    def __init__(self):
        super().__init__(
            name="내 분류 방식",
            description="설명을 입력하세요"
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        """파일을 분류하고 카테고리를 반환"""
        filename = os.path.basename(filepath)

        # 시스템 파일 제외
        if self.should_skip_file(filename):
            return None

        # 분류 로직 구현
        if filename.endswith('.pdf'):
            return "📄 PDF"
        elif filename.startswith('report'):
            return "📊 리포트"
        else:
            return "📁 기타"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 카테고리 반환"""
        return {
            "📄 PDF": "PDF 파일",
            "📊 리포트": "report로 시작하는 파일",
            "📁 기타": "기타 파일"
        }
```

### Step 3: 분류자 로드

프로그램 실행 후, 메인 메뉴에서 분류자를 로드합니다:

```
메뉴 2 → 분류 방식 선택
(프로그램이 자동으로 organizer/classifiers/ 디렉토리의 분류자들을 로드합니다)
```

또는 프로그래매틱하게:

```python
from organizer.classifier_manager import ClassifierManager

manager = ClassifierManager(DOWNLOADS_FOLDER)
manager.load_custom_classifier(
    "organizer/classifiers/my_classifier.py",
    "MyClassifier"
)
manager.set_current_classifier("custom_MyClassifier_1")
```

---

## 예제

### 예제 1: 프로젝트별 분류자

파일 이름에 프로젝트 코드가 포함되어 있을 때:

```python
class ProjectClassifier(BaseClassifier):
    def __init__(self):
        super().__init__(
            name="프로젝트별 분류",
            description="프로젝트 코드로 파일 분류"
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        filename = os.path.basename(filepath).upper()

        if filename.startswith('PRJ-001'):
            return "🟦 프로젝트 A"
        elif filename.startswith('PRJ-002'):
            return "🟩 프로젝트 B"
        elif filename.startswith('PRJ-003'):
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

### 예제 2: 클라이언트별 분류자

```python
class ClientClassifier(BaseClassifier):
    def __init__(self):
        super().__init__(
            name="클라이언트별 분류",
            description="클라이언트명으로 파일 분류"
        )
        self.clients = {
            "삼성": "🔵 삼성",
            "LG": "🔴 LG",
            "현대": "⚪ 현대",
            "SK": "🟡 SK"
        }

    def classify_file(self, filepath: str) -> Optional[str]:
        filename = os.path.basename(filepath)

        for client_name, category in self.clients.items():
            if client_name in filename:
                return category

        return "🟫 기타"

    def get_categories(self) -> Dict[str, str]:
        return {
            f"{category}": f"{client_name} 관련 파일"
            for client_name, category in self.clients.items()
        } | {"🟫 기타": "분류되지 않은 파일"}
```

### 예제 3: 우선순위별 분류자

```python
class PriorityClassifier(BaseClassifier):
    def __init__(self):
        super().__init__(
            name="우선순위별 분류",
            description="파일 이름의 우선순위 표시로 분류"
        )

    def classify_file(self, filepath: str) -> Optional[str]:
        filename = os.path.basename(filepath).lower()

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
            "🔴 긴급": "[긴급] 또는 [high] 포함",
            "🟡 중요": "[중요] 또는 [medium] 포함",
            "🟢 보류": "[보류] 또는 [low] 포함",
            "⚪ 일반": "우선순위 표시 없음"
        }
```

---

## 💡 팁

1. **정규표현식 활용**: 복잡한 패턴 매칭이 필요하면 `re` 모듈 사용
   ```python
   import re
   if re.search(r'^invoice_\d{4}', filename):
       return "💼 인보이스"
   ```

2. **파일 내용 확인**: 필요하면 파일 내용도 확인 가능
   ```python
   with open(filepath, 'rb') as f:
       content = f.read(1024)
       # 내용 기반 분류
   ```

3. **캐싱**: 자주 사용되는 데이터는 캐싱하면 성능 향상
   ```python
   self.category_cache = {}
   ```

4. **예외 처리**: 파일 접근 불가 상황 처리
   ```python
   try:
       # 파일 처리
   except (OSError, IOError):
       return "📁 기타"
   ```

---

## ⚙️ 설정 파일

분류자 설정은 다음 파일에 저장됩니다:

```
~/Downloads/.classifier_config.json
```

예시:
```json
{
  "current_classifier": "date_month",
  "classifiers": [
    "extension",
    "date_month",
    "date_year",
    "date_age",
    "date_quarter",
    "topic",
    "size"
  ]
}
```

---

## 🔗 관련 파일

- `organizer/classifiers/base_classifier.py` - BaseClassifier 인터페이스
- `organizer/classifiers/extension_classifier.py` - 확장자 분류자
- `organizer/classifiers/date_classifier.py` - 날짜 분류자
- `organizer/classifiers/topic_classifier.py` - 주제 분류자
- `organizer/classifiers/size_classifier.py` - 크기 분류자
- `organizer/classifier_manager.py` - 분류자 관리자
- `organizer/file_classifier.py` - 파일 분류 엔진

---

## ❓ FAQ

**Q: 여러 분류자를 동시에 사용할 수 있나요?**
A: 현재는 한 번에 하나의 분류자만 사용 가능합니다. 다만 각 분류자마다 파일 분류를 실행하여 여러 번 분류할 수 있습니다.

**Q: 분류자를 삭제하려면?**
A: 커스텀 분류자는 파일을 삭제하면 됩니다. 기본 분류자는 삭제할 수 없습니다.

**Q: 분류자 실행 중 오류가 발생하면?**
A: 프로그램 로그를 확인하고, 분류자의 `get_categories()` 메서드가 올바르게 구현되었는지 확인하세요.

---

**최종 업데이트**: 2024-11-11
**버전**: 2.0.0 (플러그인 시스템 추가)
