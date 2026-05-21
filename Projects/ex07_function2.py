# 주요 표준 내장 함수 (Built-in functions)
# 표준 함수는 Python 프로그램 작성 시 가장 기본적이고 필수적인 기능을 제공

# 가장 많이 사용되는 16개 정도 소개..

#1. print() : 데이터를 화면에 출력기능
#2. input() : 사용자로부터 키보드 입력을 받을 수 있는 기능
#3. type() : 데이터(객체)의 자료형을 리턴(실행하면 값을 주는)해주는 기능
#4. len() : 문자열, 리스트 등의 길이나 요소의 개수를 리턴해주는 기능
message='Hello Python'
print(len(message))

aaa=[10,20,30]
print(len(aaa)) #3
aaa.append(40)
print(len(aaa)) #4

#5.sum() : 반복가능한 객체(==대량의 데이터(리스트,튜플,딕셔너리..))의 모든 요소 합을 리턴해주는 기능
total=sum(aaa)
print(total)

#6. min(),max() : 반복가능한 데이터나 여러개의 인자(전달값..파라미터같은 거..)들 중 최소값,최대값을 리턴해주는 기능
bbb=[1,2,3,4,5,6,7]
print(min(bbb))
print(max(bbb))  

#7. abs() : 절대값을 리턴해주는 기능(absolute)
num=100
print(abs(num)) #100
num=-100
print(abs(num)) #100

#8. range() : 지정된 범위의 숫자 시퀀스(순서대로)를 생성해주는 기능
aa=range(5) #0~4
print(aa) # range라는 객체(범위값을 만들어주는 녀석==range(0,5))가 출력
for i in aa:
    print(i) 

#9. list() : 리스트를 새로 생성하거나, 다른 반복 가능한(iterable) 객채(== 대량의 객체)를 리스트 형태로 변환해주는 기능(형변환)
# 빈 리스트를 생성
my_list=list() # =[] 입력과 동일
print(my_list) #[] 

# iterable 객체를 리스트로 변환 : 문자열, 튜플, 딕셔너리, 집합 등을 리스트로...
aa= list('hello')
print(aa) #['h', 'e', 'l', 'l', 'o']

bb=list((1,2,3))
print(bb)

cc=list({'a':10,'b':20,})
print(cc) #키만 리스트로 만들어서 리턴해줌 ['a', 'b']

dd=list({100,200,300}) #집합(set)
print(dd) # set은 순서대로 저장되지 않음 해시 알고리즘에 의해..[200, 100, 300]

# 리스트의 연산자 +,*
ee=[10,20,30] +[40,50,60]
print(ee) #[10, 20, 30, 40, 50, 60]
print(len(ee)) #6

ee=[10]*5 #요소값을 반복적으로 추가해줌
print(ee) #[10, 10, 10, 10, 10]

ee=[100,200,300]*2
print(ee) #[100, 200, 300, 100, 200, 300]

ee=[1]*2+[0]*3 #1이 2개.. 0이 3개...
print(ee) #[1, 1, 0, 0, 0]
#-------------------------------

#10. map() : 반복 가능한 객체의 각 요소에 특정 함수를 적용한 결과를 리턴해 줌 
aaa=[10,20,30,40]
bbb=map(lambda n:n*10,aaa) #bbb=map(특정 기능 함수,aaa)
print(bbb) #곧 바로 리스트로 나오지않고 map 객체가 만들어짐.
print(list(bbb))

#11. filter() : map()처럼 각 요소마다 특정 함수(특정 조건을 결정하는)를 적용한 결과를 리턴해줌
scores=[70,80,40,35,95,72]
# 60점 이상만 뽑아내기..
pass_scores= filter(lambda n:n>=60, scores) #pass_scores= filter(특정 조건 기능 함수, scores)
print(pass_scores) # 리스트로 형변환 필요
print(list(pass_scores))

#12. sorted() : 반복 가능한 객체의 정렬된 새 리스트를 리턴해주는 기능 - 원본은 정렬안됨
aaa=[10,5,4,8,80,40] #aaa.sort()하면 원본 정렬이 안됨...
bbb=sorted(aaa) # 원본 aaa는 그대로
print(aaa)
print(bbb)

#13. enumerate() : 반복 가능한 자료형(리스트, 튜플, 딕셔너리)에 인덱스 번호를 포함하는 튜플로 리턴해주는 기능
aaa=[10,20,30]
for v in aaa:
    print(v)
print()

for idx,v in enumerate(aaa):
    print(idx,v)

#14. zip() : 여러개의 반복 가능한 객체들을 병렬로 묶어 튜플 반복자로 리턴해주는 기능
names=['sam','robin','hong']
ages=[20,25,30]
people=zip(names,ages)   
print(people) # 리스트로 형변환 또는 반복 문구로 묶여진 튜플들을 하나씩 접근 가능
for p in people:
    print(p)

#15. int(), float(), str(), bool(), tuple(), dict(), set() 등의 형변환 기능

#16. any(), all() : any()는 하나라도 참이면 True를 리턴, all()은 모두 참일 때만 True를 리턴
#예) 요소들 중에서 특정 조건에 해당하는 것이 하나라도 있으면... 
scores=[4,8,7,6,3,7,9]
# 특정 저뭇를 달성하지 못한 값이 하나라도 있나?
if any(n<5 for n in scores):
    print('5점을 달성하지 못한 점수가 존재함.')
if all(n<5 for n in scores):
    print('모두 5점을 달성하지 못한 점수가 존재합니다.')
else:
    print('일부는 5점 이상입니다.')
print()
#----------------------------------------------------------

# 표준함수 중에서 데이터 분석이나 ML 작업에서 많이 활용되는 [파일 입출력(처리)] 소개
# 프로그램이 종료되어도 보관하고 싶은 데이터가 있다면 Disk에 별도의 파일로 저장해야함.
# 파이썬의 표준 함수 중 파일 입출력(저장/읽기) 기능을 아주 쉽게 함수로 제공함

#1) 파일에 문자열데이터를 저장(파일에 저장을 쓰는 행동)해보기
file=open('aaa.txt','w') # mode : 'w:write'쓰기,'r:read'읽기,'a:append'덮어쓰기
file.write('This is Python programming..한글도 되냐')
file.close()
#--------------------------------

#2) 파일 데이터 읽어오기
file=open('aaa.txt','r') # mode : read
#파일을 열 때 인코딩 방식을 지정할 수 있음. ex)file=open('aaa.txt','r',encoding='UTF-8')
#데이터를 읽어오는 기능...을 호출하면.. 읽어온 값을 리턴해줌
contents=file.read()
print('읽어온 데이터:',contents)
file.close()
#----------------------------

#3)파일 이어쓰기 모드 append mode
file=open('bbb.txt','a')
file.write('aaa')
file.write('bbb')
file.write('ccc')
file.close()
#---------------------------

#줄바꿈을 하고 싶다면.. 데이터를 쓸 때(write)줄 바꿈 문자('\n')도 같이 써야함
file=open('ccc.txt','a')
file.write('apple\n')
file.write('orange\n')
file.write('banana\n')
file.close()
#------------------

#인코딩 방식에 대한 확인
file=open('long story.txt','r',encoding='UTF-16')
contents=file.read()
print(contents)
file.close()

# encoding[ default : ANSI(미국 표준협회에서 만든 표준안.(영어로만 지원) /한국어 Window os에서는 ANSI가 cp949로 지정됨. 영어권에서는 ANSI..유럽은 Windows-1252)]
#1. UTF-8 : 유니코드 문자 인코딩 방식 중 하나. 가장 널리 사용되는 인코딩
#2. UTF-16 : 유니코드 문자 인코딩 방식 중 하나. 기본문자는 16비트, 그 이상의 문자는 32비트로 인코딩됨
#3. EUC-KR : 한글 완성형 인코딩 8비트 문자 인코딩
#4. CP949 : EUC-KR의 확장형...
# (그 외에 20개 정도ㅓ...)
#------------------------------

#append mode에 대한 추가 실습
# 사용자로부터 한줄 리뷰를 계속 입력받아 파일에 저장. 단, 'quit'를 입력하면 종료하도록,..
file=open('ddd.txt','a',encoding="UTF-8")
while True:
    message=input('리뷰입력:')
    if message=='quit' or message=='그만':
        print('입력을 종료합니다.')
        break
    file.write(message+'\n')
file.close()
#-------------------------------------------

#4) 파일 저장 경로 (위치) 지정해보기 #경로 나열:/
file=open('Projects/files/aaa.txt','w') #쓰기 모드는 파일이 없으면 생성하지만..., 
# 폴더가 없으면 ERROR!!! 그래서 폴더를 미리 만들어 놓거나 파이선 명령을 통해 코드로 폴더를 생성해야함(다음 수업에 배울 module 개념 필요)
file.write('nice to meet you')
file.close()

# 상위폴더 위치 지정하는 상대 경로.../
file=open('../aaa.txt','w')
file.write('have a good day')
file.close()
        
#절대 경로 지정해보기 (권장 안함. 이유? 개발자PC 기준이 아니라, 사용자 PC 기준이라서 예측 어려움)
file=open('c:/Users/Admin/aaa.txt','w')
file.write('this is good.')
file.close()
#--------------------------------

#5) 여러 줄의 문자열도 한번에 파일에 저장할 수 있음
file=open('eee.txt','w',encoding='UTF-8')
data='''
안녕하세요.
여러줄의 데이터를 한번에 쓰기
연습해 봅니다.
This is multi line
'''
file.write(data)
file.close()

#6) 리스트의 데이터들을 파일에 저장하는 것을 한 번에 해주는 writelines()
names=['sam','robin','hong']
file=open('fff.txt', 'w')
file.writelines(names) # 이름에 속지 말기.. 여러개의 데이터를 줄바꿈해주지 않음
file.close()
#---------------------
#[해결] 리스트의 요소마다 '\n' 추가
names=['sam\n','robin\n','hong\n']
#만약 요소의 개수가 100개라면...?\n 추가 에바
#실무에서도 데이터마다 \n 있을 리가..,
names=['sam','robin','hong']
# 배열의 각 요소마다 \n을 추가해주는 기능 함수를 만들어...연결(mapping)해주기
names=map(lambda s:s+'\n',names)
file=open('ggg.txt', 'w')
file.writelines(names) 
file.close()
#----------------------------------------------

#7) File 입출력 작업을 안전하게 마치기 위해 close()를 호출해야 하지만 실수로 누락할 여지가 있어서..이를 자동으로 처리해주는 with 키워드 영역
with open('hhh.txt','w') as file:
    file.write('good day')

#영역을 벗어나면 자동 close()
#또 다른 장점: 들여쓰기로 인해.. 파일 작업에 관련된 코드들의 구별이 쉬워짐.
#실무에서 선호하는 방식.. 거의 대부분 이 방식으로 코딩함.

#8) 파일 데이터를 읽어올 때도 당연히 with와 함께...좀 긴 글은 읽을 때... 너무 많이 읽어져서 파악이 용이하지 않을 수 있음
# 보통 좀 긴 글을 읽어들여 처리할 때는 한번에 모두 읽지않고, 한 줄씩 읽어오는 방식을 선호
with open('short story.txt','r',encoding='UTF-8') as file:
    #1] 한 줄 읽기
    # line=file.readline()
    # print('한줄 문자열 확인:',line)
    
    #2] 반복문으로 여러줄(10줄) 읽기
    # for i in range(10):
    #     line=file.readline()
    #     print(i,':',line)

    #3] 한 줄씩 리스트의 요소로 읽어오기
    # lines=file.readlines() #리턴되는 값: 리스트
    # print(len(lines))
    # print(lines)

    #4] file 객체는 반복이 가능한 자료형(iterable)이기에 이 반복자를 이용하여 한 줄씩 출력이 쉽게 가능
    for line in file: #파일에서 한 줄씩 반복처리
        print(line)
print()
#------------------------------------------------------------

# 데이터 분석을 하려면 데이터셋 파일들을 읽어와야 하는데.. 이 파일들이 보통 엑셀 형태처럼 표 구조가 많음.
# 이 엑셀파일을 직접 읽어들이는 기능은 표준함수 open()으로는 불가능 [셀 구조를 이해할 수 없음.]
# 만약 읽고 싶다면... 엑셀에서 셀구조를 제외한 데이터만 쏙 뽑아서 파일로 일반 텍스트 파일로 만들어야함. 이 기능은 다행히 엑셀 프로그램에 있음.
# 각 셀 데이터를 구분하기 위해 콤마로 구분된 형식을 사용하는 .CSV 파일 형식의 데이터를 많이 사용함

#9) CSV 파일 데이터를 한 줄씩 데이터를 읽어오기
with open('member.csv','r')as file:
    for line in file:
        print('한 줄 데이터:',line)

    #일반적으로.. 한줄 데이터'sam,20,seoul'에서 원하는 칸의 값만 뽑아야하는 경우가 많음
    #콤마, 로 구분된 한 줄 데이터를 값 별로 분리하기. 작업 수행(csv파일을 분석한다고 부름.parse한다고 부름)
        name,age,address=line.split(',')
        print(name,age,address)

        #주의할 점: 파일에서 읽어들인 값을 그 생김새와 상관없이 무조건 문자열 데이터
        print(type(name),type(age),type(address))

        #그래서 age 값에 1을 더하고 싶으면 '형변환'해서 더해야함.
        #주의. 데이터셋의 첫 줄에 칸 이름(column명)이 쓰여있음. '이름','나이','주소' 이건 데이터가 아님.
        #그래서 int()로 변환하려 하면 ERROR

        #int로 바꿀 수 있는 모양새인지 확인한 후 변환시도.. 
        if age.strip().isdigit(): #isdigit() : 문자열이 숫자로만 이루어졌는 지 여부
            age_int=int(age)
            print(age_int+1)
print()
#실제 실무에서 가장 많이 하는 행위 중 하나가 csv 데이터셋에서 원하는 데이터를 추출하여 분석하는 것임.. 이를 대략적으로 경험해본 것임.

# ------------------------------------------------------------------------------------------------

#10) mode에 추가된 것들 : +키워드가 붙어 있음 [write()와 read() 둘 다 가능]

#1] 기존 파일을 제거하고 새로 쓰기 (파일이 없으면 새로 생성)
with open('example.txt','w+') as file: 
    file.write('new data....')
    #파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

#2] 기존 파일을 유지하면서 파일 끝에 새로운 데이터 추가 (파일이 없으면 새로 생성)
with open('example.txt','a+') as file:
    file.write('new data....')
    #파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

#3]기존 파일을 열고 수정할 수 있음. 커서의 위치가 처음 (파일이 없으면 ERROR!)
with open('example.txt','r+') as file:
    file.write('덮덮')
    #파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

# 수행내역
# chapter5 완료. p.351까지 읽어보기...[학습에 소개되지않은 내용 존재. 제너레이터, 스택, 힙 같은 내용도 일부 존재함. 차후에 수업에정. 가볍게 읽어보기]
# 유용한 예제가 많음. 모두 시도,.
# 그 중 P.332 데이터 분석과 유사한 예제 있음..꼭 해봐라

#----------------------------------------
#파이썬 마지막 날까지 제출할 과제 풀기..시간 날때 마다 수행하면 됨..다음 주 목요일 5시 50분 전까지
