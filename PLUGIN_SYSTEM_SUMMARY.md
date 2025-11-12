# 🎯 플러그인 기반 분류 시스템 구현 완료

## 📋 개요

파일 분류 프로그램에 **완전한 플러그인 기반 분류 시스템**을 추가했습니다. 사용자가 자신만의 분류 규칙을 정의하고 커스터마이징할 수 있는 확장 가능한 아키텍처를 구현했습니다.

---

## ✨ 주요 기능

### 1. 기본 분류자 (7가지)

#### ✅ 확장자별 분류 (기본값)
- 파일 확장자에 따라 자동 분류
- 커스터마이징 가능: 새로운 확장자, 카테고리 추가/제거
- 카테고리: Images, Documents, Videos, Audio, Archives, Code, Others

#### ✅ 날짜별 분류 (4가지 모드)
- **월별**: YYYY-MM 형식 (예: 2024-11, 2024-10)
- **연도별**: YYYY 형식 (예: 2024, 2023)
- **나이별**: 파일 나이 기준 (최근, 1개월, 3개월, 6개월, 오래된)
- **분기별**: Q1-Q4 형식 (예: 2024-Q1)

#### ✅ 주제별 분류 (패턴 기반)
- 파일명의 의미있는 패턴으로 분류
- 기본 주제: 업무, 학습, 창작, 미디어, 데이터, 개발, 개인
- 커스터마이징 가능: 새로운 주제, 패턴 추가/제거

#### ✅ 크기별 분류
- 파일 용량에 따라 분류
- 범위: 초소형(0-1MB), 소형(1-10MB), 중형(10-100MB), 대형(100MB-1GB), 초대형(1GB+)
- 커스터마이징 가능: 새로운 범위 추가/수정

---

## 🏗️ 아키텍처

### 클래스 구조

```
BaseClassifier (추상 인터페이스)
├── ExtensionClassifier (확장자)
├── DateClassifier (날짜)
├── TopicClassifier (주제)
└── SizeClassifier (크기)

ClassifierManager (플러그인 관리자)
└── FileClassifier (분류 엔진)
```

### 주요 파일

| 파일 | 설명 |
|------|------|
| `organizer/classifiers/base_classifier.py` | 기본 인터페이스 |
| `organizer/classifiers/extension_classifier.py` | 확장자 분류자 |
| `organizer/classifiers/date_classifier.py` | 날짜 분류자 |
| `organizer/classifiers/topic_classifier.py` | 주제 분류자 |
| `organizer/classifiers/size_classifier.py` | 크기 분류자 |
| `organizer/classifiers/custom_classifier_template.py` | 커스텀 분류자 템플릿 |
| `organizer/classifier_manager.py` | 플러그인 관리 시스템 |
| `organizer/file_classifier.py` | 분류 엔진 (업데이트됨) |
| `main.py` | CLI 메뉴 (업데이트됨) |

---

## 🎮 사용 방법

### 메인 메뉴에서 분류 방식 변경

```
📁 다운로드 폴더 자동 정리 프로그램
========================================================
폴더: /Users/user/Downloads
현재 분류 방식: 확장자별 분류

선택 메뉴:
  1️⃣  파일 분류 (현재 분류 방식 사용)
  2️⃣  분류 방식 변경 / 커스터마이징    ← 여기 선택
  3️⃣  오래된 파일 정리
  ...
```

### 분류 방식 관리 메뉴

```
⚙️  분류 방식 관리
========================================================

현재 등록된 분류 방식:
  1. 확장자별 분류 ✓
  2. 날짜별 분류 (월별)
  3. 날짜별 분류 (연도별)
  ...

메뉴:
  1. 분류 방식 선택          ← 다른 분류 방식으로 전환
  2. 분류 방식 커스터마이징  ← 현재 분류자 커스터마이징
  3. 돌아가기
```

---

## 🔧 커스터마이징 예제

### 1. 확장자 분류자 커스터마이징

```
메뉴 선택:
  1. 새로운 확장자 추가
  2. 기존 확장자 제거
  3. 새로운 카테고리 추가

예:
  카테고리명: 게임
  확장자들: .exe,.iso,.msi
  이모지: 🎮

  결과: 게임 폴더 자동 생성, 게임 관련 파일 분류
```

### 2. 주제 분류자 커스터마이징

```
예:
  새 주제명: 📧 이메일
  패턴들: email,mail,message,contact

  결과: 파일명에 "email", "mail", "message", "contact" 포함 시
        "📧 이메일" 폴더로 자동 분류
```

### 3. 크기 분류자 커스터마이징

```
예:
  범위명: 매우 큼 (500MB-2GB)
  최소 크기: 500 MB
  최대 크기: 2000 MB

  결과: 500MB~2GB 파일이 새 폴더로 분류
```

---

## 🛠️ 커스텀 분류자 만들기

### Step 1: 템플릿 파일 복사

```bash
cp organizer/classifiers/custom_classifier_template.py \
   organizer/classifiers/my_classifier.py
```

### Step 2: 분류자 구현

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

        if self.should_skip_file(filename):
            return None

        # 분류 로직 구현
        if "important" in filename.lower():
            return "🔴 긴급"
        elif "archive" in filename.lower():
            return "📦 보관"
        else:
            return "⚪ 기타"

    def get_categories(self) -> Dict[str, str]:
        """사용 가능한 카테고리 반환"""
        return {
            "🔴 긴급": "긴급한 파일들",
            "📦 보관": "보관할 파일들",
            "⚪ 기타": "기타 파일들"
        }
```

### Step 3: 프로그램 실행 후 메뉴에서 분류자 선택

---

## 📊 테스트 결과

```
🧪 분류자 시스템 전체 테스트
========================================================

✓ PASS: 확장자 분류자 기본 테스트 (7/7)
✓ PASS: 확장자 분류자 커스터마이징
✓ PASS: 날짜 분류자 테스트 (4가지 모드)
✓ PASS: 주제 분류자 기본 테스트 (7/7)
✓ PASS: 주제 분류자 커스터마이징
✓ PASS: 크기 분류자 테스트 (4가지 범위)
✓ PASS: 분류자 관리자 테스트
✓ PASS: FileClassifier 통합 테스트

총 8/8 테스트 통과 (100%)

🎉 모든 테스트 통과!
```

**테스트 커버리지**:
- 기본 분류자 7가지 모두 정상 작동
- 커스터마이징 기능 검증
- 파일 분류 통합 테스트
- 분류자 관리 시스템 검증

---

## 💡 특징

### ✅ 플러그인 아키텍처
- `BaseClassifier` 인터페이스로 확장 가능
- 새로운 분류 방식을 쉽게 추가 가능

### ✅ 실시간 커스터마이징
- CLI 메뉴에서 직관적인 커스터마이징
- 프로그램 재시작 없이 설정 변경 가능

### ✅ 설정 저장
- 마지막으로 선택한 분류자 자동 로드
- `.classifier_config.json`에 설정 저장

### ✅ 후진 호환성
- 기존 프로그램과 완전히 호환
- 기본값으로 "확장자별 분류" 사용
- 기존 파일들에 영향 없음

### ✅ 자동 이동
- Others, 날짜, 크기 카테고리는 자동 이동
- 다른 카테고리는 사용자 확인 필수

---

## 🔄 워크플로우 예제

### 시나리오: 프로젝트별로 파일 분류하기

```
1. 프로그램 실행
   메인 메뉴 → 2. 분류 방식 변경 / 커스터마이징

2. 분류 방식 선택
   6. 주제별 분류 선택

3. 분류 방식 커스터마이징
   1. 새로운 주제 추가

   주제명: 🟦 프로젝트 A
   패턴들: PRJ-001,ProjectA,ProjectAlpha

4. 파일 분류 실행
   메인 메뉴 → 1. 파일 분류

   결과:
   - PRJ-001_report.pdf → 🟦 프로젝트 A
   - ProjectA_design.psd → 🟦 프로젝트 A
   - 기타 파일들 → 📁 기타
```

---

## 📝 관련 문서

- **[CLASSIFIER_GUIDE.md](CLASSIFIER_GUIDE.md)** - 상세 가이드 및 예제
- **[organizer/classifiers/custom_classifier_template.py](organizer/classifiers/custom_classifier_template.py)** - 템플릿 및 예제
- **[test_classifiers.py](test_classifiers.py)** - 테스트 코드 및 사용 예제

---

## 🚀 다음 단계 (선택사항)

### 추가 기능 아이디어

1. **복합 분류자** - 여러 분류 조건 결합
   ```python
   # 예: 날짜와 주제를 함께 고려
   CompositeClassifier(date_classifier, topic_classifier)
   ```

2. **분류자 프로필** - 상황별 분류 설정 저장
   ```
   프로필: "일일 정리" → 날짜별 분류
   프로필: "프로젝트 정리" → 주제별 분류
   ```

3. **정규표현식 지원** - 더 강력한 패턴 매칭
   ```python
   r"^invoice_\d{4}_.*\.pdf$"
   ```

4. **분류자 체인** - 여러 분류자 순차 적용
   ```
   1단계: 날짜별 분류 (폴더 구조)
   2단계: 주제별 분류 (각 날짜 폴더 내 재분류)
   ```

5. **조건부 분류** - 파일 내용 기반 분류
   ```python
   # PDF 내용 텍스트 분석
   # 이미지 EXIF 데이터 분석
   ```

---

## 📞 지원

문제가 발생하거나 새로운 분류자를 만들 때:

1. **[CLASSIFIER_GUIDE.md](CLASSIFIER_GUIDE.md)** 확인
2. **[custom_classifier_template.py](organizer/classifiers/custom_classifier_template.py)** 참고
3. **[test_classifiers.py](test_classifiers.py)** 에서 사용 예제 확인

---

## 📊 시스템 구성도

```
메인 프로그램 (main.py)
    ↓
    ├─→ FileClassifier
    │    ↓
    │    └─→ ClassifierManager
    │         ↓
    │         ├─→ ExtensionClassifier
    │         ├─→ DateClassifier
    │         ├─→ TopicClassifier
    │         ├─→ SizeClassifier
    │         └─→ CustomClassifier (사용자 정의)
    │
    ├─→ OldFileCleaner
    ├─→ DuplicateDetector
    └─→ FileMonitor
```

---

**구현 완료**: 2024-11-11
**버전**: 2.0.0 (플러그인 시스템 추가)
**상태**: ✅ 프로덕션 준비 완료

모든 기능이 테스트되었으며 즉시 사용 가능합니다! 🎉
