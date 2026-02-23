"""
간단한 계산기 프로그램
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

def calculator():
    """메인 계산기 함수"""
    print("=" * 40)
    print("     간단한 계산기 프로그램")
    print("=" * 40)
    
    while True:
        print("\n연산을 선택하세요:")
        print("1. 덧셈 (+)")
        print("2. 뺄셈 (-)")
        print("3. 곱셈 (*)")
        print("4. 나눗셈 (/)")
        print("5. 종료")
        
        choice = input("\n선택 (1-5): ")
        
        if choice == '5':
            print("\n계산기를 종료합니다. 감사합니다!")
            break
        
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("첫 번째 숫자를 입력하세요: "))
                num2 = float(input("두 번째 숫자를 입력하세요: "))
                
                if choice == '1':
                    result = add(num1, num2)
                    print(f"\n결과: {num1} + {num2} = {result}")
                elif choice == '2':
                    result = subtract(num1, num2)
                    print(f"\n결과: {num1} - {num2} = {result}")
                elif choice == '3':
                    result = multiply(num1, num2)
                    print(f"\n결과: {num1} × {num2} = {result}")
                elif choice == '4':
                    result = divide(num1, num2)
                    print(f"\n결과: {num1} ÷ {num2} = {result}")
                
            except ValueError:
                print("\n오류: 올바른 숫자를 입력해주세요!")
        else:
            print("\n오류: 1-5 사이의 숫자를 선택해주세요!")

if __name__ == "__main__":
    calculator()
