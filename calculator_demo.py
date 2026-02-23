"""
간단한 계산기 프로그램 - 데모 버전
사칙연산(덧셈, 뺄셈, 곱셈, 나눗셈)을 수행합니다.
"""

def add(x, y):
    """덧셈"""
    return x + y

def subtract(x, y):
    """뺄셈"""
    return x - y

def multiply(x, y):
    """곱셈"""
    return x * y

def divide(x, y):
    """나눗셈"""
    if y == 0:
        return "오류: 0으로 나눌 수 없습니다!"
    return x / y

def main():
    """계산기 데모"""
    print("=" * 50)
    print("        간단한 계산기 프로그램 - 데모")
    print("=" * 50)
    print()
    
    # 데모 계산들
    print("[계산 예제들]\n")
    
    # 덧셈
    num1, num2 = 10, 5
    result = add(num1, num2)
    print(f"[+] 덧셈: {num1} + {num2} = {result}")
    
    # 뺄셈
    num1, num2 = 20, 8
    result = subtract(num1, num2)
    print(f"[-] 뺄셈: {num1} - {num2} = {result}")
    
    # 곱셈
    num1, num2 = 6, 7
    result = multiply(num1, num2)
    print(f"[*] 곱셈: {num1} x {num2} = {result}")
    
    # 나눗셈
    num1, num2 = 100, 4
    result = divide(num1, num2)
    print(f"[/] 나눗셈: {num1} / {num2} = {result}")
    
    # 소수 계산
    num1, num2 = 15.5, 2.5
    result = add(num1, num2)
    print(f"[+] 소수 덧셈: {num1} + {num2} = {result}")
    
    # 0으로 나누기 오류 테스트
    num1, num2 = 10, 0
    result = divide(num1, num2)
    print(f"[!] 0으로 나누기: {num1} / {num2} = {result}")
    
    print()
    print("=" * 50)
    print("[안내] 대화형 계산기를 사용하려면:")
    print("       터미널에서 'python simple_calculator.py'를 실행하세요!")
    print("=" * 50)

if __name__ == "__main__":
    main()
