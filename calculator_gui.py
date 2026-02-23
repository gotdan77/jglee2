"""
GUI 계산기 프로그램
Tkinter를 사용한 그래픽 인터페이스 계산기
"""

import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("간단한 계산기")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        
        # 계산식 저장
        self.expression = ""
        
        # UI 생성
        self.create_widgets()
        
    def create_widgets(self):
        # 결과 표시 영역
        self.result_var = tk.StringVar()
        result_frame = tk.Frame(self.root, bg="#2b2b2b", pady=20)
        result_frame.pack(fill=tk.BOTH, expand=True)
        
        result_label = tk.Label(
            result_frame,
            textvariable=self.result_var,
            font=("맑은 고딕", 24, "bold"),
            bg="#2b2b2b",
            fg="#ffffff",
            anchor="e",
            padx=20
        )
        result_label.pack(fill=tk.BOTH, expand=True)
        self.result_var.set("0")
        
        # 버튼 프레임
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 버튼 레이아웃
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '=']
        ]
        
        # 버튼 생성
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                if btn_text == '=':
                    if j == 2:  # 첫 번째 = 버튼은 건너뛰기
                        continue
                    # = 버튼은 2칸 차지
                    button = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("맑은 고딕", 18, "bold"),
                        bg="#0078d4",
                        fg="white",
                        relief=tk.FLAT,
                        command=lambda: self.calculate()
                    )
                    button.grid(row=i, column=j, columnspan=2, sticky="nsew", padx=2, pady=2)
                else:
                    # 숫자 버튼
                    if btn_text.isdigit() or btn_text == '.':
                        bg_color = "#3c3c3c"
                        fg_color = "white"
                        cmd = lambda x=btn_text: self.add_to_expression(x)
                    # 연산자 버튼
                    elif btn_text in ['+', '-', '*', '/', '%']:
                        bg_color = "#505050"
                        fg_color = "white"
                        cmd = lambda x=btn_text: self.add_to_expression(x)
                    # C 버튼
                    elif btn_text == 'C':
                        bg_color = "#d13438"
                        fg_color = "white"
                        cmd = self.clear
                    # 백스페이스 버튼
                    else:  # ⌫
                        bg_color = "#d13438"
                        fg_color = "white"
                        cmd = self.backspace
                    
                    button = tk.Button(
                        button_frame,
                        text=btn_text,
                        font=("맑은 고딕", 18, "bold"),
                        bg=bg_color,
                        fg=fg_color,
                        relief=tk.FLAT,
                        command=cmd
                    )
                    button.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # 그리드 크기 조정
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
    
    def add_to_expression(self, value):
        """수식에 값 추가"""
        if self.expression == "0" or self.result_var.get() == "오류":
            self.expression = ""
        self.expression += str(value)
        self.result_var.set(self.expression)
    
    def clear(self):
        """수식 초기화"""
        self.expression = ""
        self.result_var.set("0")
    
    def backspace(self):
        """마지막 문자 삭제"""
        if self.expression:
            self.expression = self.expression[:-1]
            if self.expression:
                self.result_var.set(self.expression)
            else:
                self.result_var.set("0")
    
    def calculate(self):
        """계산 실행"""
        try:
            if self.expression:
                result = eval(self.expression)
                # 정수인 경우 소수점 제거
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                self.result_var.set(str(result))
                self.expression = str(result)
        except ZeroDivisionError:
            self.result_var.set("0으로 나눌 수 없음")
            self.expression = ""
        except:
            self.result_var.set("오류")
            self.expression = ""

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
