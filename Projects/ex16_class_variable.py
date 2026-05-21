# 클래스 변수와 메소드-- 객체를 생성하지 않아도 사용이 가능한 멤버 [클래스명. 멤버명]

# 클래스를 설계할 때 미리 만들어둔 변수로서 객체로 만들지 않아도 클래스에 1개씩 존재하는 변수
# 보통, 같은 클래스의 객체들이 같은 값을 '공유'하는 목적으로 사용하는 변수를 클래스 변수로 만들어 사용

# '신림 고등학교' 학생들의 명단 관리 솔루션.. 서비스 개발
# 학생마다 다른 정보[이름, 학년]를 저장하는 Student 클래스를 선언 후 객체 생성
# 학생들의 학교명을 저장할 건데.. 모두 같은 학교의 학생들임.굳이 객체마다 그 값을 가질 이유 없어보임.
# 모든 학생객체들이 '신림 고등학교' 하나의 변수값을 공유하는 것이 더 효율적, '클래스 변수'로 만들 수 있음.
class Student:
    # 이 클래스에 존재하는 클래스 변수
    school_name='신림 고등학교'
    def __init__(self,name,grade):
        self.name=name   # 학생마다 다른 이름 (인스턴스 변수)
        self.grade=grade # 학생마다 다른 학년 (인스턴스 변수)
#----------------------------------------

s1=Student('지민','1학년') #이름,학년
s2=Student('윤호','2학년')

# 각 객체마다 갖고있는 값을 출력
print(s1.grade+':'+s1.name +'-'+s1.school_name) #Student class에 선언된 클래스 변수도 내 것인양 사용 가능
print(s2.grade+':'+s2.name+'-'+s2.school_name)
print()

#school_name 이라는 클래스변수는 객체마다 존재하는 변수가 아님.
# 그래서 위처럼s1.xxx s2.xxx라는 형태처럼 객체명으로 접근하는 것이 어색
# 그래서 클래스 변수의 사용은 가급적[클래스명, 멤버명]으로 사용하는 것을 권장!!(객체의 멤버가 아닌 듯 사용!!!)

print(s1.grade+':'+s1.name +'-'+Student.school_name) 
print(s2.grade+':'+s2.name+'-'+Student.school_name)
print()
#클래스 변수도 값 변경 가능
Student.school_name='송파 고등학교'
print(s1.grade+':'+s1.name +'-'+Student.school_name) 
print(s2.grade+':'+s2.name+'-'+Student.school_name)
print()

#클래스 변수가 있으니 클래스 메소드도 존재함.[클래스명, 메소드명()]으로 호출
#그래서 객체 생성 없어도 호출 가능
#(파스칼 표기 쌍봉낙타 단어마다 대문자)
class MyClass:
    #일반 메소드 (객체 생성했을 때만 사용가능 함수)
    def show(self):
        print('This is show method...')
    
    #클래스 메소드(객체를 생성하지 않아도 호출할 수 있는 함수)
    #이 메소드가 클래스 메소드라는 것을 .. 파이썬에게 알려줘야함. 즉, 표식을 해야함.
    #이 때 사용하는 문법이 ['데코레이터'@]라고 부름
    #이 데이터는 쉽게 이해하면 파이썬이 읽믄 주석이라고 보면 됨
    @classmethod
    def output(self):
        print('This is output class method!!!')


#일반 메소드는 객체를 생성하지 않으면 호출이 불가능
# MyClass().show() #객체생성 후 메소드 호출
# show()   # ERROR
# MyClass.show() # ERROR

#객체 생성 없이 클래스 메소드를 호출해보기
MyClass.output()
#----------------------------------------

# chapter8-2[~p.471] 읽어 483~487p 손토딩, 488~495p까지는 안배움
# class설계 엽습.. 공유폴더 seoul 파일의 한줄 데이터 저장하는 클래스 설계(변수,생성자,출력기능)해보기
