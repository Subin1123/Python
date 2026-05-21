#프로그램의 진행 순서를 제어하는 문법
#조건문, 반복문, + 기타 제어문

#1. 조건문 if, if-else, if-elif
#1) if
age=5
if(age<20): #조건문의 실행이 하나라도 적혀있어야함. 그렇지않으면 ERROR
    print("미성년자입니다. 시청지도가 필요합니다.") #다른 언어는 {소속에 중괄호 씀. 파이썬만 '들여쓰기'..}
#의도적으로 한 줄 띄기. 보기 좋게
print("여기는 if문과는 상관 없는 실행문입니다.")

#조건 영역의 실행문이 여러줄이어도 됨
age=15
if(age<20):
    print("미성년자입니다. 시청지도가 필요합니다.")
    print("다른 컨덴츠를 시청하세요.")
print('지금까지 넷플릭스였습니다.') #if문과 상관 없는 실행문.
print()
#---------------------------

#2) if-else
age=35
if(age>=20):
    print("환영합니다. 문 나이트입니다.")
    print("신나게 노세요~.~")

    #영역 안에는 출력 기능 말고, 다른 모든 코드 작성 가능.
    n=10
    n+=20 #n=n+20
    print('n:',n)
else:
    print('ㅃㅇ~')
    print("다음 기회에~")

#2-1) if문의 중첩사용
age=25
if(age<20):
    print('꺼져!')

    if(age>=18):
        print("뒷문으로...^^")
else:
    print('성인이시네요. 환영합니다.')
    
    gender='female'
    if(gender=='female'):
        print('할인해드립니다.')
    else:
        print('정가 그대로^^')
    print('필요한 것이 있으면"찬호박"을 찾아주세요.')
print('지금까지 문나이트였습니다.^^')
print()
#-----------------

#3) if-elif
score=75
if(score>=90):
    print('A학점')
    print('아주 우수합니다~~')
elif(score>=80):
    print('B학점')
    print('우수합니다~~')
elif(score>=70):
    print('C학점')
    print('준수합니다~~')
elif(score>=60):
    print('D학점')
    print('분발하세요~~')
else:
    print('F학점')
    print('거 너무한 거 아녀!!!')
print()
#----------------------------------

#4) 조건이 2개 이상인 경우 [ and, or, not : 논리연산자의 활용]

#4-1) and :점수 90 이상이고, 결석이 1개 이하인 경우에만 A+ 부여
score=95
absent_days= 13 #결석 횟수
if(score>=90 and absent_days<=1):
    print("A+학점입니다. 최우수 성적입니다.")
else:
    print("최우수 성적은 될 수 없습니다.")
print()

#4-2) or :이벤트 당첨조건 - 리뷰를 작성했을 때.. 특정 단어('좋아요')가 있거나 또는 최소 20글자 이상 작성한 리뷰
review='오늘 신발이 도착했어요.' #review=input('리뷰입력:')
review='오늘 신발이 도착했어요.좋아요.'
review='오늘 신발이 도착했어요.이거 너무 편하고, 빨리 도착해서 만족해요.' #맨 아래 것만 적용됨. 덮어쓰기 된다***
if('좋아요.'in review or len(review)>=20):
    print('이벤트가 당첨됐어요.!')
else:
    print('탈락!! 원하는 글자가 없거나 글이 너무 짧아요!!')
print()

#4-4) not : 나이가 성인이 아니면 ...조건문구를 그대로 표현
age=15
if(not age>=20):
    print('미성년')
else:
    print('성인')
print()

#5) 크다/작다 외에 . .. '같다'조건식<<도 많이 사용됨.

#강아지 키우는 게임 
print("@ 강아지 키우기 @")
print("------------------------")
print("1.밥먹기")
print('2.산책하기')
print('3.목욕하기')
print("------------------------")
# menu=input('메뉴선택:')
print()
menu=1
#메뉴선택에 따른 처리..
if(menu=='1'):
    print('아구아구 맛있다..')
elif(menu=='2'):
    print('와우~~ 신난다!')
elif(menu=='3'):
    print('으아!!짜증나!!')
else:
    print('잘못된 메뉴 번호를 입력했습니다.')
print()
#------------------------------------------

#6)특이한 pass 키워드(예약어(이미 있는 언어))--아직 미완성 작업 중일 때 사용함
a=50
if(a<100):
    print('aaa')
elif(a<200):
    pass #아무 동작도 하지 않음. 실행문의 위치에 '에러가 나지않게' 존재할 뿐.
elif(a<200):
    pass
print()

#7) 조건식을 쓸 때 소괄호() 생략 가능(더 많이 씀)
a=5
if a<10:
    print('aaa')
else:
    print('bbb')
print()
#--------------------------------

#8) 조건에 따라 실행될 실행문이 한 줄이라면..조건식과 실행문을 한줄에 작성해도 됨(코드의 간결-One line if문) 
#8.1)if 축약
age=25
if age>20:print('Adult')
print()

#8.2)if-else 축약
#예) 사용자의 숫자가 홀수인지 짝수인지 구별
#number=int(input('숫자 입력 :'))
number=10

#[원래방법]
if number%2==0:
    print('even')
else:
    print('odd')

#한 줄로 줄이기...[조심. 순서가 이상함 조건식의 그림을 연상해야 함..]
print('even') if (number%2==0) else print('odd')
print()

#8.3) if-elif 축약 - 형식: 실행문A if(조건1) else 실행문B if(조건2) else 실행문C
menu=4
print('Hello') if(menu==1) else print('Nice') if(menu==2) else print('Good')
print()
#----------------------

#9) 위 한줄 줄여쓰기의 특이한 사용법 [삼항연산자: Ternary Operator]
#(다른 언어에서는 ?: 이라는 삼항연산자가 별도로 존재)

#예) 사용자가 입력한 2개의 숫자 중 큰 값을 max_value라는 변수에 저장하기
num1=10
num2=5

#방법1) 원래방법
if num1>num2:
    max_value=num1
else:
    max_value=num2

#방법2) 한 줄로 줄이기- 삼항연산자
max_value=num1 if(num1>num2) else num2
# num1 ^ if(num1>num2) ^ else num2 (3항)

print(f'큰값은: {max_value} ')

#예2)조금 더 조건이 많은 경우의 삼항연산자 사용 - 성적에 따른 학점 산출 프로그램
score=75
grade='A학점' if score>=90 else 'B학점' if score>=80 else 'C학점' if score>=70 else 'D학점' if score>60 else 'F학점'
print(f"당신의 학점은:{grade}")
print()
#----------------------------------

#10) 파이썬 0과 값이 없는 것을 제외하고는 모두 참True로 인식함.
data=10 #T
data=0 #F
data='hello' #T
data='' #F
data=[10,20,30] #리스트 #T
data=[] #빈 리스트 #F 
if(data):
    print('참입니다.')
else:
    print('거짓입니다.')
print()

#[사용사례]
#사용자의 입력이 있는 지 확인하기!!
#text=input('글씨를 입력하세요:')
text=''
if not text:
    print('글씨를 입력하지 않았습니다.')
else:
    print(f'입력한 글은:{text}')
print()
#------------------

#조건문에서 변수를 사용할 때 주의할 점...
#[1] 특정 조건일 때만 변수값이 변경되는 상황
aa='Hello'
n=5
if n<10:
    aa='nice'
print(f'aa변수의 값:{aa}')
print()

#[2] 특정조건일 때만 만들어지는 변수를 영역 밖에서 사용하는 문제!!
kk=None #해결!!!!!!
n=15
if n<10:
    kk='good'
print(f'kk의 값:{kk}')
print()
#------------------------------------------------------------

#2. 반복문 while
a=10    #성립 안될 때까지 계속 출력 멈추려면 Ctrl+c
while(a<5):
    print('aaa')
    #조건식에 사용한 변수의 값을 변경하면.. 조건 결과가 달라질 수 있음.
    #이를 이용하면 반복 횟수를 제어할 수 있음., 횟수 자체를 입력해 제어할 순 없음
    a=a+1
print()

#사례- 특정 조건을 달성할 때까지 반복작업 수행..[ex.게임의 전투 참여 레벨 체크]
level=0
while(level<10):
    print('훈련!! 레벨업!!',level)
    level+=1

print('전투 참여!!')
print()

#반복횟수의 결정은 하나의 코드로 결정되지 않음.
# 1)제어변수의 초기값
# 2)제어 조건
# 3)제어변수의 연산
# 위 세가지를 모두 고려해 결정됨...

# 그럼 'hello'라는 글씨를 출력하는 실행문을 5번 반복 수행하도록 하고싶다면?
a=0
while(a<5):
    print('Hello')
    a+=1
print()

a=0
while(a<10):
    print('Hello')
    a+=2
print()

a=5
while(a<10):
    print('Hello')
    a+=1
print()

a=5
while(a<5):
    print('Hello')
    a-=1
print()

# 위처럼 반복횟수이 결정은 여러 방법으로 구현 가능함.
# Tip. 잘 모르겠다면.. 무조건 초기값은 0..조건은 <횟수.. 연산은 +=1

# 반복문의 실행문 영역에 print()만 사용가능한 것은 아님. 모든 코드가 가능함. 키보드 입력도 가능
#예1) 사용자로부터 정수를 5번 입력받으면서 짝/홀 수인지에 대한 판별 결과 출력
# a=0
# while(a<5):
#     num=int(input('정수 입력:'))
#     if(num%2==0):
#         print('even')
#     else:
#         print('odd')
#     a+=1

#예2) 사용자로부터 정수를 5번 입력 받으면서 그 값들을 모두 더한 누적값을 출력
# a=0
# total=0
# while(a<5):
#     num=int(input('정수 입력:'))
#     total= total+num #누적값
#     a+=1

# print("누적값:",total)
# print("입력된 값의 평균", total/5)

#참고, 문자열의 결합 + 를 통해 문자열을 누적하는 형태도 가능
ss=""
ss=ss+"aaa"
ss=ss+"bbb"
ss+="ccc"
print(ss)
print()
#----------------

#[다른 사례] 반복에 사용하는 제어변수의 값을 이용할 수도 있음
n=1
while(n<10):
    ##print(3,"x",n,"=",3*n )
    print(f'{3}x{n}={3*n}') #print('{}x{}={}'.format(3,n,3*n))
    n+=1
print()

#[다른 사례] 조건식에 사용하는 값을 변수가 가진 값으로 지정하는 것도 가능
#사용자가 입력한 숫자만큼 반복하도록...
# num=int(input('반복횟수:'))
# a=0
# while(a<num):
#     print('nice')
#     a+=1
# print()
#-------------------------------------------

#while문의 조건을 감싼 소괄호 생략 가능 -- 대부분 생략
a=0
while a<10:
    print("good")
    a+=1
print()
#-------------------------------------------

#3. for- in 문-- 특정 횟수를 반복할 때 while보다 더 간결
# 소괄호 쓰면 안됨!!ERROR
for n in [1,2,3,4,5]: #[]리스트 안에 있는 요소(값)들을 한번에 하나씩 뽑아와서 n 변수에 넣어주면 반복
    print(n)
print()

#리스트[]의 값을 일일이 나열하기 짜증.. 
# 그래서 파이썬에 내장된 기능(함수)중에 차례대로 숫자를 만들어주는 range()함수 이용
for n in range(5): # [0~4] 5개의 숫자를 만들어 줌. 무조건 0부터
    print(n)
print()

for n in range(5,10): #5~9
    print(n)
print()

#2씩 증가하고싶다면
for n in range(0,10,2): #start,end전, 간격(step) 0~9까지 2씩
    print(n)
print()


#반복할 때 숫자가 작아지게 하고 싶다면..
for n in range(10,0,-1): #10~0전까지...1씩 감소
    print(n)
print()

# 5단 구구단 출력
dan=5
for n in range(1,10):
    print(f"{dan}x{n}={dan*n}")
print()

#5단 구구단 역순으로 출력해보기
dan=5
for n in range(9,0,-1):
    print(f"{dan}x{n}={dan*n}")
print()

#Hello라는 글씨 5번 출력
for n in range(5): #0~4
    print('Hello')
print()

#k=int(input())
k=1
for n in range(k):
    print('Hello')
print()

#[응용] 글자 수만큼 반복하면서 'GOOD'출력해보기
word='PYTHON '
for n in range(len(word)):
    print('GOOD')
print()

#[별외.] 문자열 데이터는 한 문자 데이터가 연속으로 배열된... 리스트와 같음
#for 문을 사용할 때 .. 리스트 자리에 .. 문자열 데이터가 있어도 됨.
for n in word:
    print(n)
print()
s=''
for n in word:
    print(n)
    s+=n+"_"
print(s)
print()
#------------------------------------------

#중첩 반복문..
for a in range(3):
    print('세트:',a+1)

    for b in range(5):
        print('푸시업:',b+1)
    print()

#중첩 반복문을 이용하여 2~9단 모두 출력하기
for dan in range(2,10): #2~9
    for i in range(1,10):#1~9
        print(dan,"x",i,"=",dan*i)
    print()
print()
#----------------------------------------

#4. 기타 제어문 - break, continue [반복문을 제어하기 위한 제어문 키워드]
for n in range(1,11):
    #특정 조건이 되었을 때 ..반복문을 멈추고 싶다면..
    if n==5:
        break

    print('n:',n)
print()

for n in range(1,11):
    #특정 조건이 되었을 때.. 반복문을 멈추고 싶다면...
    if n==5:
        continue

    print('n:',n)
print()


#[활용 예1] 무한 루프를 멈추는 곳에 활용 가능
n=0
while True:
    print("afternoon")

    n+=1
    if n==10:
        break
print()

#[활용2] 사용자로부터 점수를 계속 입력받아 총합을 구하는 프로그램(단, 입력에 -1이 들어오면 종료)
total=0
# while True:
#     num=int(input("숫자입력:"))
#     if num==-1:
#         break

# while,for 중 어느 것을 것인가?
# for : 반복횟수 예측 될 때
# while : 특정 조건이 될 때까지 반복할 때.. 반복 횟수 예측 X

# 반복문은 대량의 데이터를 다룰 때 많이 사용됨.
# 파이썬의 리스트, 튜플, 딕셔너리에서 활용됨... 

# 수행
# 조건문 chapter3 [~p.185] 읽기
# 반복문 chapter4는리스트와 딕셔너리를 함께 소개하고 있어서... 읽을 때 예습하 듯이 가볍게 읽기...
# 반복문 처리 학습은 chapter4-3 [p.230 ~ p.246] 읽기

# 수행 과제
# 1. chapter3 &chapter 4-3 [직접해보는 손코딩],[마무리],[도전과제]
# 2. Q4

# hi=input(':')
# if '안녕' in hi:
#     print('안녕하세요.')

# import datetime
# time=input(':')
# now=datetime.datetime.now()
# if '시' in time:
#     print(f'{now.hour}시')

# word=input(':')
# print(word)

output=""
for i in range(1,10):
    for j in range(0,i):
        output+="*"
    output+="\n"
    print(output)