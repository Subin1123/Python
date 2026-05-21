# 문제2. 사용자로부터 정수 2개를 입력받아서 둘 중 작은 값을 구하여 출력하는 프로그램을 
# 작성하시오.  단, 같은 값이면 그 값이 출력되도록 하시오.
num1=int(input('정수1:'))
num2=int(input("정수2:"))
if num1>num2:
    print(num2)
elif num1<num2:
    print(num1)
else:
    print(num1)