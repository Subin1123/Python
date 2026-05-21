# 문제9. 
# 프로그램 사용자로부터 두 개의 실수를 입력 받아서 2개의 변수를 저장하자. 
# 그리고 두 변수의 사칙연산 결과를 출력해보자.
# print("두 개의 실수를 입력하면 사칙연산 결과를 출력하는 프로그램입니다.")

# num1=float(input('첫번째 실수: '))
# num2=float(input('두번째 실수: '))
# print("덧셈값 :",num1+num2)
# print("뺄셈값 :",num1-num2)
# print("곱셈값 :",num1*num2)
# print("나눗셈값 :",num1/num2)
print("두 개의 실수를 입력하면 사칙연산 결과를 출력하는 프로그램입니다.")

num1 = float(input("첫번째 실수: "))
num2 = float(input("두번째 실수: "))

print(f"덧셈값: {num1 + num2}")
print(f"뺄셈값: {num1 - num2}")
print(f"곱셈값: {num1 * num2}")
print(f"나눗셈값: {num1 / num2}")