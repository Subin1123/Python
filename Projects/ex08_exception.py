#예외 처리 Exception

# 문제가 있는 상황을 말하는 용어 2개
#1. Error(오류) : 문법적으로 문제가 있어서 실행조차 불가능한 문제
#2. Exception(예외) : 실행 중(Run Time) 문제가 발생

# Exception의 대표적인 예
#1) 개발자가 작성한 로직이나 계산을 잘못한 경우 : 배열(리스트)의 인덱스 번호 오류...
#2) 네트워크나 하드디스크의 파일제어 오류 

# 예외처리는 예외가 발생하지 않도록 처리하는 것이 아니라, 예외가 발생하더라도 다운되지않고, 다음 코드들이 이어서 실행되도록 하는 문법
print("예외처리에 대해 알아보기-----------")
print()

#1) ERROR 상황
# 10=a 문법 자체가 ERROR,아예 처음부터 실행조차 되지않음,,. 안내 문구도 출력안됨.(해결: 문법 수정) SyntaxError
# try-except 문에 들어가도 ERROR

#2) 예외 상황
# print(10/0) # 0 나눗셈 불가능, 문법은 맞음..<<문법적 오류는 아니지만 수행이 불가능한 case..
# ERROR처럼 코드가 멈추긴 하지만, 이 코드 전에 있던 모든 코드들은 정상 수행됨.

# 예외가 발생하면... 그 줄 아래가 모두 실행되지 않음.
# 즉, 프로그램 전체가 여기서 멈춤. 즉, 앱이 다운되는 것임.
# 여기서 에러가 발생하더라도 그 아래 모든 줄이 실행되지 못하는 문제를 해결.. 하는 것을 '예외처리'라고 부름

# 예외처리하는 모습을 실습해보기 위해 대표적인 4가지 상황 처리해보기.
#1) 0 나눗셈
n=0
try:
    print(10/n)
except:
    print('0으로 나눗셈을 할 수 없어요.')

#2)리스트의 인덱스 번호를 잘못 사용하는 경우
aaa=[10,20,30]
try:
    print(aaa[3])
except:
    print('잘못된 인덱스 번호입니다.')

#3) 다른 자료형과의 연산 [문자열 + 숫자]
try:
    print('aaa'+10)
except:
    print('문자와 숫자는 연산이 안돼요.')

#4) 바꿀 수 없는 자료형으로 형변환을 시도
try:
    print(int("12ab"))
except:
    print('12ab는 정수로 변환될 수 없어요.')
print()

#오류 가능성이 있는 코드는 try에 성공했을 때만 실행하는 코드를 병도의 영역에 구분해 작성하는 것이 더 가독성이 좋음
#ex) 정수를 입력 받아 제곱하는 작업..방법 2가지

#[1] try 블럭만으로 처리하는 코드
# try:
#     number=int(input('정수 입력:')) #error가 발생할 수 있는 여지가 있는 코드
#     print('입력한 정수의 제곡:'number**2) #성공했을 때 처리할 코드
# except:
#     print('정수만 입력하세요.')

# #[2] 성공했을 때 처리하는 코드를 분리하는 else 영역으로 사용하는 코드
# try:
#      number=int(input('정수 입력:'))
# except:
#     print('정수만 입력하세요.')
# else:
#     print('입력한 정수의 제곡:'number**2) #성공했을 때 처리할 코드

# print()
#------------------위 내용은 기능적인 부분보다는 코드의 가독성을 위한 문법. 필수가 아님.

# 예외상황과 상관 없이 무조건 수행할 작업이 있다면... finally 마침내.. 라는 영역에 작성
try:
    file=open('aaa.txt','r') #무지개 로드(stream)가 열림
    print(file.read()) #스트림을 통해 데이터를 읽어오기 
    # (예외 발생시키기)
    # print(file.reaf())
    # file.close() #file 처리 작업의 끝에 반드시 해야하는 필수 작업..
except:
    print('예외가 발생했어요.')
finally:
    #예외가 발생하든 안하든 무조건 실행할 코드를 이 곳에 작성
    print('파일 스트림을 닫겠습니다.')
    file.close()
#---------------------------------
print()

#예외상황이 발생했을 때 그 정보를 알고 싶다면? 예외 정보를 가진 Exception이라는 객체(변수+함수)를 이용
try:
    print(10/0)
except Exception as e: #Exception객체
    print('예외발생')
    print('예외종류:',type(e))  #<class 'ZeroDivisionError'>
    print('예외이유:',e)

try:
    nnn=[10,20,30]
    print(nnn[5])
except Exception as e:
    print('예외발생')
    print('예외종류:',type(e))   # <class 'IndexError'>
    print('예외이유:',e)

# try: 
#     number=int(input('input:'))
# except Exception as e:
#     print('예외발생')
#     print('예외종류:',type(e)) #입력을 숫자가 아닌 다른 걸로 했을 때 형변환 안됨. <class 'ValueError'>
#     print('예외이유:',e)
# print()

# try 영역 안에 예외가 여러개 발생될 여지가 있다면 어떤 예외인지 대응하기 어려움...'
# 이 때, Exception의 종류를 이용해 구분하여 대응
# ex) 사용자로부터 정수 2개를 입력받아 나눗셈하는 프로그램

#--------------------------------------------------------------

#[추가] 강제로 예외를 던지는 문법 키워드 raise [ 다른 언어들에서는 throw라고 부름]

#ex) 원래 파이썬은 음수를 입력해도 Error 아님. 근데 이 프로그램에서 양수만 원함.즉, 음수 입력 시 예외 발생으로 만들고 싶을 때
#[방법] if-else 문으로 해결..
# num=int(input('input number:'))
# if num<0:
#     raise Exception #강제로 예외를 발동!!!!!!
# else:
#     print('num:',num)
# print()

#[예외처리 해보기]
try:
    num=int(input('input number:'))
    if num<0:
        raise Exception #강제로 예외를 발동!!!!!!
    else:
        print('num:',num)
except:
    print('양수만 입력')         
#===========================================================================
# exception이 발생하면.. 그 코드 이후부터는 실행 안됨.
print()
print('-'*20)
print('프로그램 종료')

#chapter 6 완료...수행과제 동일. 6교시부터

