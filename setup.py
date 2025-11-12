#!/usr/bin/env python3
"""
라이브러리 자동 설치 스크립트
"""

import subprocess
import sys

def install_requirements():
    """필수 라이브러리 자동 설치"""
    requirements = [
        'watchdog>=3.0.0',  # 파일 모니터링
    ]

    print("필수 라이브러리를 설치하고 있습니다...")
    for package in requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package, "-q"])
            print(f"✓ {package} 설치 완료")
        except subprocess.CalledProcessError:
            print(f"✗ {package} 설치 실패")
            sys.exit(1)

    print("\n모든 라이브러리 설치가 완료되었습니다.\n")

if __name__ == "__main__":
    install_requirements()
