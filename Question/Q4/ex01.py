# 문제1. 사용자로 부터 정수 하나를 입력받아라. 입력받은 정수의 절대값을 출력하는 프로그램을 
# 작성하시오. 
num=int(input('정수입력:'))
if num>=0:
    print(num)
else:
    print(num*(-1))