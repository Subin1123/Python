# 문제1. 입력 받은 두 정수를 나누었을 때 얻게 되는 몫과 나머지를 출력하는 프로그램을 작성 
# 해보자. 예를 들어 7과 2가 입력되면 몫으로 3, 나머지는 1이 출력되어야 한다. 
print("두 정수를 나누었을 때 얻게 되는 몫과 나머지를 출력하는 프로그램")
dividend=int(input('첫번째 수:'))
divisor=int(input('두번째 수:'))
print(f'몫:{dividend//divisor}')
print(f'나머지:{dividend%divisor}')