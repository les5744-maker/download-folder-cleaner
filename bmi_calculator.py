def calculate_bmi(weight, height):
    """
    BMI를 계산하는 함수

    Args:
        weight (float): 체중 (kg)
        height (float): 키 (m)

    Returns:
        float: BMI 값
    """
    bmi = weight / (height ** 2)
    return round(bmi, 2)


def get_bmi_category(bmi):
    """
    BMI 값에 따른 체중 상태를 반환하는 함수

    Args:
        bmi (float): BMI 값

    Returns:
        str: 체중 상태
    """
    if bmi < 18.5:
        return "저체중"
    elif 18.5 <= bmi < 23:
        return "정상"
    elif 23 <= bmi < 25:
        return "과체중"
    elif 25 <= bmi < 30:
        return "비만"
    else:
        return "고도비만"


def main():
    """BMI 계산기 메인 함수"""
    print("=" * 40)
    print("BMI (체질량지수) 계산기")
    print("=" * 40)

    try:
        # 사용자 입력 받기
        weight = float(input("\n체중을 입력하세요 (kg): "))
        height = float(input("키를 입력하세요 (m): "))

        # 유효성 검사
        if weight <= 0 or height <= 0:
            print("체중과 키는 0보다 커야 합니다.")
            return

        # BMI 계산
        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)

        # 결과 출력
        print("\n" + "=" * 40)
        print(f"당신의 BMI: {bmi}")
        print(f"체중 상태: {category}")
        print("=" * 40)

        # BMI 기준표 출력
        print("\n[BMI 기준표]")
        print("저체중: 18.5 미만")
        print("정상: 18.5 ~ 23 미만")
        print("과체중: 23 ~ 25 미만")
        print("비만: 25 ~ 30 미만")
        print("고도비만: 30 이상")

    except ValueError:
        print("올바른 숫자를 입력해주세요.")
    except Exception as e:
        print(f"오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
