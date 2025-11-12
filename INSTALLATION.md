# 설치 및 실행 가이드

## 📦 설치

### 1단계: 라이브러리 설치 (자동)

```bash
cd /path/to/download-organizer
python3 setup.py
```

이 명령은 필요한 모든 라이브러리(watchdog)를 자동으로 설치합니다.

### 2단계: 수동 설치 (선택사항)

```bash
pip3 install -r requirements.txt
```

또는

```bash
pip3 install watchdog
```

## ▶️ 실행

### 기본 실행

```bash
python3 main.py
```

또는 실행 권한이 있으면:

```bash
./main.py
```

### 백그라운드 실행 (Mac/Linux)

터미널을 종료해도 계속 실행:

```bash
nohup python3 main.py > download_organizer.log 2>&1 &
```

### 테스트

프로그램을 테스트하려면:

```bash
python3 test_program.py
```

이 명령은 임시 폴더를 만들어 모든 기능을 테스트합니다.

## 🔧 시스템 요구사항

- **Python**: 3.6 이상
- **OS**: macOS, Linux, Windows
- **메모리**: 최소 100MB
- **디스크**: watchdog 설치를 위해 50MB 필요

## ✅ 설치 확인

다음 명령으로 설치 확인:

```bash
python3 -c "import watchdog; print('✓ watchdog 설치됨')"
```

## 🚀 빠른 시작

```bash
# 1. 저장소로 이동
cd ~/Downloads/download-organizer

# 2. 라이브러리 설치
python3 setup.py

# 3. 프로그램 실행
python3 main.py
```

## 📍 경로 확인

사용자의 Downloads 폴더 경로:

```bash
# 기본 경로 확인
echo $HOME/Downloads

# 또는 Python으로 확인
python3 -c "from pathlib import Path; print(Path.home() / 'Downloads')"
```

## 🔄 자동 실행 설정

### macOS (LaunchAgent)

`~/Library/LaunchAgents/com.download-organizer.plist` 파일 생성 후:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.download-organizer</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/path/to/main.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
</dict>
</plist>
```

활성화:
```bash
launchctl load ~/Library/LaunchAgents/com.download-organizer.plist
```

### Linux (Cron)

```bash
# 매주 일요일 22:00 실행
crontab -e
```

추가:
```
0 22 * * 0 cd /path/to/download-organizer && /usr/bin/python3 main.py
```

### Windows

작업 스케줄러에서 새 작업 생성:
- 트리거: 시작할 시간 설정
- 작업: `python3 "C:\path\to\main.py"` 실행

## 🐛 문제 해결

### 문제: "ModuleNotFoundError: No module named 'watchdog'"

**해결:**
```bash
python3 setup.py
```

### 문제: "Permission denied"

**해결:**
```bash
chmod +x main.py setup.py
```

### 문제: "No such file or directory"

**해결:**
```bash
# 올바른 경로 확인
pwd
# 현재 디렉토리 파일 확인
ls -la
```

### 문제: "Python not found"

**해결:**
```bash
# Python 버전 확인
python --version
python3 --version

# Python3 설치 (macOS)
brew install python3
```

## 📞 지원

문제가 발생하면:

1. 문서 확인: `README.md`, `GUIDE.md`
2. 테스트 실행: `python3 test_program.py`
3. 로그 확인: 터미널 출력 또는 로그 파일

## 🔗 관련 파일

- `main.py` - 메인 프로그램
- `setup.py` - 자동 설치 스크립트
- `requirements.txt` - 의존성 목록
- `organizer/` - 프로그램 모듈들
- `README.md` - 프로젝트 소개
- `GUIDE.md` - 사용 가이드

---

준비가 완료되었습니다! 행운을 빕니다! 🎉
