# 문제3. 
# 사용자로부터 정수 3개를 입력받아 정수형 변수 a, b, c 에 각각 저장한 후, 조건문을 
# 사용하여 이들 변수 중 가장 큰 값을 가진 변수의 값을 max라는 이름의 정수형 변수에 
# 대입하고 출력하는 프로그램을 작성하시오.

a=int(input('정수1:'))
b=int(input('정수2:'))
c=int(input('정수3:'))
if a>=b and a>=c:
    max_value= a
elif b>=a and b>=c:
    max_value= b
elif c>=b and c>=a:
    max_value= c
print('가장 큰 수:',max_value)
 