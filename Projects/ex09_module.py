# 모듈 : 하나의 py 파일에 모든 코드를 작성하면 기능 별로 관리하거나 재사용하기 어려움

#모듈은 여러 변수와 함수를 갖고 있는 코드 파일의 집합체

#모듈의 종류
# 1) 표준 모듈: 파이썬에 기본으로 내장되어 있어서 별도의 다운로드 설치 필요 없이 import만 하면 사용 가능 [표준 함수는 아님. 즉, import를 해야만 함] 
# 2) 외부 모듈: 파이썬 설치할 때 같이 설치된 pip(CLI로 패키지 인스톨러 프로그램-package installer for python)으로 다운로드 설치 후 import하여 사용

# 먼저 표준 모듈 중 활용이 많은 모듈들...

#1. math 모듈 : 수학적 연산기능(함수)을 모아놓은 모듈~ ML에서 많이 활용
import math #모듈 적용

print(math.sin(1))
print(math.cos(1))
print(math.log(100,10)) #로그 값(x,밑수)10의 몇승을 하면 100?
print(math.log(8,2))
print(math.floor(3.7)) #소수점 내리기(제거)[ floor :바닥 ] ,3
print(math.ceil(3.2)) #소수점 올리기[ ceil :천장 ] ,4
#반올림은 math 모듈을 이용하지않고 .. 표준 함수 round() 이용
print(round(3.7)) #4
print(round(3.4)) #3

# 함수가 아닌 값을 가지는 변수도 모듈 안에 존재
print(math.pi)
#----------------------------

#1.1 모듈을 사용할 때마다 math라는 모듈 명을 쓰고, 함수명을 쓰기에... 좀 번거로움
# 모듈명이 길면.. 더 짜증날 듯
# 그래서 import 하면서 module명을 다르게 바꿔 부를 수 있음.
import math as m
print(m.pow(4,3)) #4의 3제곱=4**3, pow 제곱(power)

#1.2 모듈 안에 있는 기능 중에서 매우 자주 사용하는 기능이 있다면... 모듈명을 쓰는 것조차 짜증
#import 할 때, 표준함수처럼..함수명만 쓰면 되도록.. 모듈 전체가 아닌 함수만 import할 수 있음
from math import floor, ceil #(추가 가능)
print(floor(3.7))
print()
#----------------------------------------------------------------

#2. random 모듈 : 랜덤값 제공 기능을 가진 모듈
import random

print(random.random())  #0.0~0.999999999   (앞)모듈의 이름. (뒤)함수의 이름
print(random.randrange(10)) #0~9까지 정수 중 랜덤
print(random.randrange(5,16)) #5~15까지 정수 중 랜덤

# 리스트 요소 중에서 랜덤하게 값을 선택..
aaa=[1,2,3,4,5]
print(random.choice(aaa)) #랜덤하게 1개 선택
print(random.sample(aaa,3)) #랜덤하게 3개 선택 ~순서 없음. 리스트로 결과 나옴

#[예] 로또 번호 추천...
lotto= list(range(1,46)) #1,2,3,4,....45
print(lotto)
#로또 번호 45개 중 6개를 랜덤하게 선택
nums=random.sample(lotto,6)
print(nums)

#낮은 번호 순으로 정렬
nums.sort()
print(nums)
print()
#------------------------------------

#3. os 모듈 : 운영체제와 관련된 기능 모듈
import os 

print('현재 작업폴더:',os.getcwd()) #current working directory
print('현재 폴더목록:', os.listdir()) #현재 폴더의 파일 및 폴더 목록

# 폴더 만들기
# os.mkdir('image')
#존재하는 폴더명을 다시 만들려고 하면 에러!! 그래서 존재하지 않을 때만 만들도록...
if not os.path.isdir('image'):
    os.mkdir('image')

# 폴더 삭제하기
if os.path.isdir('image'):
    os.rmdir('image')

#파일명 변경해보기
if os.path.exists('aaa.txt'):
    os.rename('aaa.txt','new name.txt')

# 폴더 위치 이동
print('현재 폴더 위치:',os.getcwd())
os.chdir('..') #.. = 상위 폴더로...
print('현재 폴더 위치:',os.getcwd())
os.chdir('Python')
print('현재 폴더 위치:',os.getcwd())
# cmd 혹은 터미널 창에서 작성했던 대부분의 명령어들은 파이썬 코드로 실행시킬 수 있음.
os.system('dir') #터미널에 dir 명령어를 쓰는 것과 동일한 기능
os.chdir('Projects')
os.system('dir')
#함수를 사용하는 데 취소선같은 것이 보이면.. 더 이상 사용을 권장하지 않는다는 뜻. deprecated되었다고 함.
import subprocess
subprocess.run('dir',shell=True) #shell:컴터와 나 사이에 대화하는 거
subprocess.run('python ex01_print.py',shell=True)
print()
#----------------------------------------

#4. datetime 모듈 : 날짜와 시간 관련 기능 제공 모듈
import datetime

#현재 날짜와 시간 얻어오기
now= datetime.datetime.now()     #datetime은 변수 함수 다 갖는다.모듈 안에 객체가 있 (앞-모듈.뒤-객체)
print(now)
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)
print()

#특정 시간 변경 기능
future=now.replace(year=(now.year+1))
print(future)
print(now)
print()

# 경과시간 같은 것을 계산해야 하는 경우가 있음
# 경과시간을 계산하기 편하게.. 시간의 기록을 카운팅한 값이 존재함
print(now.timestamp()) #...1970-01-01-00:00:00부터 밀리세컨드마다 카운팅된 값
print()

#타임스탬프로 기록값 숫자를 통해 특정 작업이 얼만 소요되었는지 확인 가능
start= datetime.datetime.now() #이 순간의 시간 (작업 시작 직전)
#특정 작업
for n in range(1000):
    print (n,end='  ')
end= datetime.datetime.now() #이 순간의 시간 (작업 끝 직후)

#경과 시간 계산: (종료시간) - (시작시간)
elipsed_time=end-start
print('경과시간:',elipsed_time)
print()

#날짜 계산 프로그램 만들기
a_day=datetime.datetime(2026,4,29) #특정 날짜 만들기
today=datetime.datetime.now()
print('개강일로부터:', today-a_day) #시간도 포함해 나옴
print('개강일로부터:', (today-a_day).days, '일 경과') # 일수만 계산
print()

#5. time 모듈
import time

print('3초간 프로 그램을 정지하기.. 잠시만 기다리세요..')
time.sleep(3) #특정 시간 멈춤 (초)
print('프로그램이 다시 시작됩니다.')

#타임스탬프로 간단히..
print(time.time())
print(time.time_ns()) #nano second 단위

#-------------------------------------

#6. urllib 모듈 : URL(Uniform Resource Location:인터넷 주소(위치))관련 기능 제공 모듈
from urllib import request
url=request.urlopen('https://www.naver.com')
data=url.read()
print(data)

