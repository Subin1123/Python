# 함수 (function 기능): 특정 기능을 수행하는 코드를 모아놓은 코드영역
# 예) 로그인 함수 (+로그인 기능 코드들), 회원가입함수(=회원가입기능 코드들), max함수(=최대값울 구해주는 기능 코드들),..

# 특정 기능을 작성한 코드 영역을 만들고 필요할 때 마다 호출call하여 코드가 실행되도록...

# 파이썬에서 함수 종류
#1. 표준(내장) 함수 : 이미 파이썬에서 만들어서 내장해 놓은 함수들 print(),input(),len()...
#2. 외부 함수 : 기존 개발자들 또는 업체에거 만들어 라이브러리 형태로 제공하는 함수. 사용하려면 import 키워드 불러서 사용( 다음 module 수업에서 소개)
#3. 개발자 정의 함수 (오늘 학습할 내용)

#코드가 써있는 영역을 구분하기 위해 보통 기능의 이름을 영어로 작성 (변수이름 명명 규칙과 같음. 스네이크 표기법 사용.단, 보통 변수는 명사형 단어를 사용하고 함수는 동사형 단어를 사용 권장)
#이름(식별자)옆에 소괄호()가 반드시 있어야 함. 이를 통해 변수명과 구별이 가능
# age<---변수
# login()<--함수

# 파이썬은 영역을 구분할 때 들여쓰기를 통해 소속을 구분함. 다른 언어들은 {}중괄호 사용

#1. 함수 정의 문법 def [define]
def show():
    print('show function')
    #이 영역 안에 여러 줄의 코드가 있어도 됨
    print('aaaa')
# 함수를 만들었다고 실행되지 않음. 이 특정 기능을 사용하겠다고 호출해야만 함수 코드가 실행됨.
# 1.1 함수 호출
show()
#1.2 여러번 호출도 가능
show()
print('hello')
print()
#------------------
# 함수의 출력문이 매번 같은 글씨가 출력됨...
# 내가 전달할 값을출력해주는 기능(function..함수)를 만들어 보기

#2. 함수의 값을 전달(파라미터 이용)
def show_name(name):#파라미터(소괄호 안)== 매개변수 전달된 값을 받는 변수
    print('Welcome!',name)

#함수를 호출하면서 파라미터의 값을 전달
show_name('sam')
show_name('robin')
print()

#매개변수는 2개 이상일 수도 있음
def output(a,b):
    print('a:',a)
    print('b:',b)

output(10,20)
# output(100) #값 하나만 주면 오류 ERROR
# output(100,200,300) # ERROR

#결국 파라미터의 개수만큼 반드시 값을 전달해야만 함. 안하면 에러..
# 근데 경우에 따라서는 값 전달하지 않으면 기본 값을 보여주고 싶을 수도 있음.
# 함수의 파라미터에 기본값(default value)를 지정해 놓을 수 있음.

#3. 함수 파라미터에 default value 지정
def display(a=1,b=2):
    print('a:',a)
    print('b:',b)

display(100,200)
display(100) #b 값은 기본 값으로 지정
display()
display(b=2000) #파라미터를 선택해 값 전달 가능
print()

# 근데 기능을 만들다 보면, 전달값이 몇개인지 미리 특정하기 어려운 경우도 있음.
# [예, 전달 받은 모든 값 출력, 또는 모든 값들의 총합, 값들 중 최대값,,등등] 
# 해결법1) 아예리스트로 값들 전달 받기
def cal_total(number_list):
    print('전달받은 값들의 총합은:',sum(number_list))

cal_total([10,20,30,40,50,60])
#이 함수는 반드시 리스트로 묶어서 값들을 전달해야만 함..
# cal_total(100,200,300) ERROR

#4. 가변 파라미터-- 개수 제한 없이 값 전달... 자동으로 list 형태도 받게 된,(단, 값을 전달하는 쪽에서 list를 만드는 것이 아님)
def nice(*values):
    print('전달 받은 값들의 개수:', len(values))
    #개별 값을 반복문으로 출력도 가능
    for v in values:
        print(v)
# 값 전달의 개수를 다르게 호출해보기
nice()
nice(10)
nice(10,20)
nice(10,20,30)
nice(10,20,30,40)
print()

# 대표적으로 파이썬에서 제공되는 표준 함수 중에서 min(), max() 함수가 가변 파라미터를 사용
m=max(10,20,30)
print(m)

m=max(40,78,46,79,20,13,45)
print(m)
print()
#--------------------------------

#5. 같은 이름의 함수를 또 정의하면 기존 함수를 덮어씀
def output(a):
    print('다시 만든 output a:',a)

output(100)
# 저 위에서 만들었던 파라미터 2개짜리 output 함수를 호출하려 하면 ERROR
#output(200,300) error
print()

#파이썬에서 이미 만들어서 제공하는 표준(내장)함수와 같은 이름의 함수를 만들면(정의하면) 표준함수는 사라지고, 사용 불가!!
def max():
    print('내가 만든 max()함수')

max()
# max(10,20,30) error

# 변수 이름을 전할 때도 가끔 실수호 표준함수명을 써서 문제가 되는 경우도 있음. 조심
min=1000 # 표준함수 min()을 변수명으로 덮어버림
print(min)
# min(100,200,300) #표준함수 min() 발동되지않음. 에러 발생
print()

#그래서 변수명을 정할 때 의심되면 .._value 같은 접미사를 붙이는 게 좋음. min_value, max_value,sum_val,len_num...
#-------------------------------------------

# 함수를 정의하는 코드보다 호출하는 코드를 먼저 쓰면 ERROR
# ggg()

# def ggg():
#     print('ggg function')
#---------------------------------------------

#6. 리턴 하는 함수-- 함수 안에서 print()로 출력하는 것이 아니라 실행(연산) 결과를 함수를 호출하는 쪽으로 되돌려 주는 문법 return
# def aaa():
#     return 100

# num=aaa()
# print(num)

# num2=aaa()*10
# print(num2)

# 당연히 리턴 값은 정수 외에 어떤 자료형이든 가능
def bbb():
    return 'hello'

s=bbb()
print(s)

#input(),max(),min() 표준함수들이 모두.. 리턴을 해주는 함수였음.
# score=input()
# m=max()
# min_value=min()

# 매번 같은 값을 리턴 받으면 별로 쓰임새가 없으니..
# 의미를 가진 기능으로 만들기 위해..
# 예) 전달받은 값 2개를 더해 결과를 리턴(반환)하는 기능을 만들어 보기..
def add(x,y):
    return x+y
    # z=x+y
    # return z

num=add(3,5)
print(num)
print()

#함수를 쓰는 활용 예) 두 정수를 전달받아 두 수의 차를 계산하여 그 값을 리턴해주는 기능(단, 음수가 나오지 않도록..)
def subtract(x,y):
    if (x>y):
       return x-y
    else:
        return y-x
num=subtract(3,5)
print(num)

num=subtract(5,3)
print(num)
print()

#6.1 함수 안에서 return 키워드를 만나면 함수의 실행은 멈춤. 함수의 작업을 종료하는 목적으로도 활용
def aaa():
    print('aaa function')
    return #리턴 옆에 값 없어도 됨. 값 없이 돌아감
    print('Hello')

aaa()

#[활용 사례] 특정 조건에서 함수 종료하기..
# print(10/0) #연산 불가 ..0 나누기는 에러

# 두 정수를 받아 나눗셈의 결과를 출력해주는 기능함수 만들기
def divide(a,b):
    if b==0:
        print('0으로 나눗셈을 할 수 없어요.')
        # 더 이상 함수 작업을 하지마!!
        return
    
    print("나눗셈의 결과:", a/b)

divide(10,2) #ㅇㅋ
divide(10,0) #조치가 없으면 에러
print()

#6.2 return 값이 없는 함수의 리턴을 받아보면>> NOne
def bbb():
    print('bbb function')

m=bbb()
print(m) #None
print()

#6.3 return 값은 원래 1개만 가능함.. 근데 여러개가 가능한 것처럼 보임
def ccc():
    print('ccc function!!!')
    return 100,200,300 #사실은 자동으로 ()소괄호로 묶은 Tuple 1개가 리턴됨.

# 함수의 리턴이 3개니까 변수도 3개 차례대로 받을 수 있음
n1, n2, n3=ccc() #Tuple 덩어리의 요소를 분해하여 받을 수 있었음,,, 그 상황임.
print(n1)
print(n2)
print(n3)
print()

nnn=ccc() #tuple 덩어리를 리턴 받음
print(nnn)
#튜플의 요소를 분해할 때 변수의 개수가 맞지 않으면 에러
# n1,n2=ccc() 에러

#6.4 return값 여러개의 자료형 종류 달라도 상관 없음
def ddd():
    return 100, 3.14, True, 'good' #사실은 자동으로 ()소괄호로 묶은 Tuple 1개

v=ddd()
print(v)
print()
#--------------------------------------------------------------
#[추가] 전역변수(global variable)와 지역변수(local variable)에 대한 이해

# 함수 안에 만든 변수= 지역변수

def hhh():
    age=20 # 여기서 처음 등장한 변수.. 첫 생성.. 이 변수를 지역변수라고 함
    print(age)

hhh()
# print(age) ERROR = 지역변수를 그 함수 지역 밖에서 사용할 수 없음

name='sam' #함수 밖에 있는 변수는 전역변수(이 문서 전체에서 인식 가능한 변수)
def sss():
    print('name:',name)

sss() #호출
print('이름:', name)
print()
#근데... 이 전역변수를 사용만 하는 것이 아니라 ... 변경을 시도하면...
# 더 이상 전역변수가 아니라 새로운 지역변수를 만들어 냄.
def ttt():
    name='robin' # 값을 변경하는 순간.. name은 새로운 지역변수가 됨.
    print('ttt:',name) #robin

ttt()
print('함수 밖:',name)
print()

#만약 함수 지역 안에서 전역변수의 값 변경을 시도하고 싶다면...global 키워드 필요..
def rrr():
    global name # 이 영역 안에서 name은 global (전역) 변수를 사용하겠다는 선언(!!무조건 변수 사용보다 먼저 쓰여야함.)
    name='park' #전역변수로 인식되었으면...
    print('rrr:', name) #park

rrr()
print('함수 밖:', name)
print()
#----------------------------------------------------

#7.재귀함수 reculsive call - 함수 안에서 다른 함수를 호출할 수 있음 나아가 본인 함수 안에서 본인 함수를 다시 호출할 수도 있음.
def ggg():
    print('ggg function')


def iii():
    print('this is  iii function')
    ggg() # 다른 함수를 호출 할 수도 있음.
    print('iii function END!!')

iii()
print()

#함수 안에서 본인을 다시 호출하는 것도 가능. 이를 재귀호출이라고 함.

def kkk():
    print('I am kkk function')
    kkk() #이를 재귀호출이라고 함 ...무한 반복과 흡사...while True와는 달리 일정 반복 후레 에러 발생!! 멈춤
# kkk() #error
# 리커시브 콜을 하면 함수가 계속 만들어져서 메모리 문제 발생..
# 그래서 무한 루프처럼 실행되다가 결국 다운됨... 에러!!

# 재귀호출을 올바르게 가용하려면 함수의 호출이 멈추도록 종료가 가능한 형태로 구현해야함.
def ppp(n):
    if(n==0): return
    print('ppp function:',n)
    ppp(n-1)
    print('aaa')

ppp(5)
print()
#------------------------------------------------------

#8.람다함수 lambda . 코드 간단한 함수의 정의를 단순하게 한 줄로 축약!! 
#8.1 간단한 기본 함수 
def eee(a):
    return a*10

print(eee(2))

#8.2 람다 lambda 함수
fff=lambda a:a*10 #키워드 생략. 그리고 한 줄로... 특이하게, 함수 이름 대신... 변수에 람다함수 저장
# 이 변수가 함수의 코드를 갖고 있기에 
#변수지만 마치 함수의 이름처럼 호출 식별자로 사용할 수 있음.
print(fff(3))
print()

# 람다함수는 간단한 함수들 더 간결히 표현하려는 문법
# 그냥 함수를 만들고 호출할 때는 굳이 사용할 필요 없음 

# 람다함수는 어떤 함수를 파라미터로 함수를 전달해야할 때. 사용됨..

# 고차 함수 -함수를 파라미터로 받는 함수

# 함수도 값처럼 변수에 대입하는 것이 가능

a=10
b=a # a가 가진 값을 변수b에 대입
print(b) #10

#위와 마찬가지로..
def www():
    print('www function')

ooo= www #함수명 뒤에 소괄호 쓰지 않음!!!!!!XXXXXXX.. 함수(=코드 덩어리)의 코드를 준 것임
print(ooo)

#결국 ooo변수는 www함수명처럼 코드를 갖고 있음...
#그렇기에... 
www() #함수명 호출.. 함수가 가진 코드들이 실행됨..
ooo() #변수명 호출할 건데... 원래 안돼야하는데... 변수가 코드를 갖고 있기에.. 실행됨.

#이런 특징을 활용하여.. 특정 기능의 코드들을 구현함...
# 이를 활용한 표준함수 몇개 소개(2개)
aaaa=[1,2,3,4,5]
def cal_square(num):
    return num*num

# bbb=[]
# bbb.append((cal_square(aaa[0])))
# bbb.append((cal_square(aaa[1])))
# bbb.append((cal_square(aaa[2])))
# bbb.append((cal_square(aaa[3])))
# bbb.append((cal_square(aaa[4])))
# 위 작업을 쉽게..
# 리스트의 각 요소마다 특정한 함수가 연결되어 실행되도록 해주는 측별한 표준 기능 함수 map()
bbbb=map(cal_square,aaaa)
print(bbbb) #map되었다는 표시만 출력됨
print(list(bbbb)) #리스트로 변환

# cal_square함수의 코드가 매우 간결하니 별도의 def로 정의하지 말고
# 바로 map()하면서 람다함수로 정의...
cccc=map(lambda n:n*n,aaaa)
print(list(cccc))

# 요소마다 적용될 함수의 코드를 조금 수정하는 것도 어렵지 않음.
# 제곱-> 세제곱
dddd=map(lambda n: n**3,aaaa)
print(list(dddd))

#-----------------------------------------------------

#[추가] doc string -함수의 첫 줄에 위치하며 기능이 무엇인지 설명하는 용도의 따옴표 3개

# 이름을 전달받아 환영인사를 출력해주는 기능함수 만들기(정의)
def show_name(name):
    '''이 함수에 이름을 전달하면 환영인사를 해줍니다.''' # 이를 doc string이라고 부름
    print(f'{name}님 환영합니다.')

show_name('sam')
show_name('robin')

