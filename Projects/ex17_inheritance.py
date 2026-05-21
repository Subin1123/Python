# 상속 - inheritance -- 이미 설계된다른 클래스를 상속받아 새로운 멤버만 추가하는 문법

# 문법보다는 대략적으로 상속받는다는 것을 알아보는 예제

#1. 게임 캐릭터 종류: Robot, FlyRobot, SwimmingRobot
# Robot : 이동기능, 공격 기능
# FlyFobot : 이동기능, 공격기능, +나는 기능
# SwimmingRobot : 이동기능, 공격기능, +수영기능

# 캐릭터마다 보유한 기능이 달라서 각각의 class 설계도를 만들어야함

class Robot:
    #이동기능
    def move(self):
        print('아장아장')
    #공격기능
    def attack(self):
        print('주먹발사')

#로봇 객체 생성
r=Robot()
r.move()
r.attack()
print()

# 공중유닛 [Robot + 나는 기능]
class FlyRobot(Robot):
    # 로봇이라면 가져야할 기본 기능(이동,공격) 다시 반복 작성하기 짜증
    # 저 위 Robot class 설계도면에 이미 이동과 공격 기능이 있으니..
    # 이를 상속받아 개로운 기능만 추가하면 더 빠르게 설계 가능

    #새로운 기능(나는 기능)
    def fly(self):
        print('난다')
    
#공중유닛 로봇 객체 생성
fr=FlyRobot()
fr.move()
fr.attack()
fr.fly()
print()

# 해상 유닛 [Robot + 수영 기능]
class SwimmingRobot(Robot):
    #이미 move(),attack()은 이미 보유
    def swimming(self):
        print('음파음파')

#수영 로봇 객체 생성
sr=SwimmingRobot()
sr.move()
sr.attack()
sr.swimming()
print()
#---------------------------------------------

#2. 상속 문법에 대해 조금 더 알아보기
# First 클래스 <-  Second 클래스 < - Third 클래스 (화살표있는 쪽이 parents... 상속 받는 쪽을 child)

class First:
    #초기화함수(생성자)를 만들어 멤버변수 a 만들기
    def __init__(self):
        self.a=10
        print('First class constructor!')
    #멤버함수(메소드) 정의
    def show(self):
        print('a:', self.a)

#-----------------------
# First class를 상속하는 Second class를 생성하기
class Second(First):
    # 이 클래스도 초기화 함수(생성자)를 만들어 새로운 멤버변수를 추가할 수 있음
    def __init__(self):
        # 파이썬 언어에선 자식 클래스의 생성자를 명시적으로 사용할 때는 
        # 반드시 부모 클래스의 생성자를 명시적으로 호출해야만 상속이 됨.
        # 상속해주는 클래스를 [부모클래스(parent) or 슈퍼클래스(super)]
        # 상속 받는 클래스는 [자식(child)클래스 or 서브(sub)클래스]
        
        # 부모 클래스의 생성자를 명시적으로 호출!!
        super().__init__() #가급적 부모 생성자 호출 코드를 첫 줄에 작성하는 것을 권장.(다른 언어는 필수)

        #본인만의 멤버 추가
        self.b=20
        print('Second class construcrtor')

    # 상속받은 First의 show()출력기능함수의 기능을 재정의해 개선.. override
    def show(self):
        # print('a:',self.a)
        # a변수는 First 클래스의 멤버이며.. 이 값을 출력하는 기능은
        # 이미 First 부모 클래스의 show()로 만들어져 있고, 이를 상속해왔기에..
        super().show() #부모 것은 부모가 출력. 내 것은 내가 출력
        print('b:',self.b)


print('---------------------------------')
#Second 객체 생성
s=Second() # 상속은 부모 클래스의 멤버만 뽑아 오는 것이 아니라.. 자식객체를 생성할 때 그 안에 부모객체로 생성하여 사용하는 문법 (러시안 마트료시카 인형처럼)..
# Second객체만 생성해도 First 객체의 생성자 함수가 실행되는 것을 확인할 수 있음
# 상속 받으면 부모객체의 멤버를 내것인양 쓸 수 있도록 해주는 것임
print(s.a) # 부모객체의 멤버를 내것인양
print(s.b) # 자식만의 고유 멤버
print()

# 멤버 변수의 값을 직접 출력하는 것 짜증
# 멤버 변수의 값을 출력해주는 기능함수 이용
# 가만보니.. 상속받은 First 클래스에 show()라는 출력 기능함수가 존재함
# s.show()
# 위 기능은 a변수만 출력해줌..
# 즉, 상속받은 기능 함수가 마음에 들지 않을 때 이를 재정의하여 기능을 개선하도록 함.
# 이를 함수의 오버라이드(override) 라고 부름
# 재정의를 하면...
s.show() # 재정의된 Second show()가 발동함.

# Second를 상속하는 Third 클래스 만들어보기 [조부모(부모)<- 부모(ㅈㅏ식)<- 자식(손주)]
class Third(Second):
    def __init__(self):
        super().__init__()
        print('Third class constructor')
        self.c=30
#-----------------------------------
t= Third()
print(t.a,t.b,t.c)
print()
#-----------------------------

#[상속 마무리 예제]
# 어떤 대학교 앱 회원데이터 저장 [회원 종류 여러개]
# 일반 회원: 이름, 나이
# 학생: 이름, 나이, 전공
# 교수: 이름, 나이, 연구 과제
# 근로학생: 이름, 나이, 전공, 업무

#1] 일반 회원
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print('Person 객체 생성')

    def show(self):
        print('이름:',self.name)
        print('나이:',self.age)

p=Person('sam',20) #초기화할 때 값이 무조건 필요??
p.show()
print()

#2] 학생 회원
class Student(Person):
    def __init__(self, name, age, major):
        super().__init__(name, age) # 부모의 멤버는 부모가 초기화..
        self.major=major # 내건 내가..
        print('Student 객체 생성')
    #상속받은 show()는 [이름, 나이]만 출력함. 그래서 기능 개선 override 재정의
    def show(self):
        super().show() #부모의 값들은 부모의 출력 기능으로 
        print('전공:',self.major)

stu=Student('robin',23,'ai web')
stu.show()
print()     

#3] 교수 회원
class Professor(Person):
    def __init__(self,name, age, subject):
        super().__init__(name, age)
        self.subject= subject
        print('Professor 객체 생성')
    def show(self):
        super().show()
        print('연구과제:',self.subject)    

#-------------------------------------
pro=Professor('park',45,'ai analysis')
pro.show()
print()

#4] 근로학생
class AlbaStudent(Student):
    def __init__(self, name, age, major,task):
        super().__init__(name, age, major)
        self.task=task
        print('AlbaStudent 객체 생성')
    def show(self):
        super().show()
        print('업무:',self.task)
#-------------------------------------
alba=AlbaStudent('hong',25,'data','pc management')
alba.show()
print()

#-------------------------------------------------