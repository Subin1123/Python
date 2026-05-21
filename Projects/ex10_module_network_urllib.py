# 데이터를 분석을 통한 서비스를 개발하려면 데이터를 수집해야함.(정식 수업은 2부 수업에서.., 오늘은 맛보기~.~)
# 이 수집한 데이터는 크게
# 1. 회사나 개인이 가진 매출 데이터, 회원 데이터, 설문자료 등 엑셀파일같은 형태의 데이터일 수도 있고...[파일 입출력 기능사용]
# 2. 날씨정보, 채용 정보, 행사 정보 등 웹을 통해 서비스되는 데이터일 수도 있음. [urllib request,requestsa(외부 모듈),BeautifulSoup(외부모듈)]
 
# 이렇게 애플리케이션 서비스를 개발할 때 사용할 데이터를 공개해주는 기술을 OPEN API라고 부름.
# 웹 데이터를 불러와서 분석하여 원하는 정보를 추출하는 직업이 서비스를 개발할 때 거의 필수기술

# 간단하게 웹 데이터를 읽어오는 실습을 위한 URL 경로 이동
# 표준 모듈을 이용하여 웹 데이터 읽기 구현
from urllib import request

#1] 일반적인 텍스트파일 읽기
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
url=request.urlopen(address)
data=url.read()
print(data) #한글이 깨져보임
print('-'*30)
#한글을 해독하기 위해 UTF-8방식으로 해독(디코딩=decoding)
print(data.decode('UTF-8'))
#-------------------------------------
print()
print()

# 실제 웹데이터들은 보통 표 형태 안에.. 값들이 칸 별로 구분되어 존재하는 경우가 많음.(회원정보, 매출 데이터, 날짜병 온도.. 등)
# 이런 엑셀 형태의 파일은 너무 무거워서..(용량이 커서) 값들만 추출하여 제공해 줌..
#2] 대량의 데이터를 주는 파일 읽기 
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/bbb.txt'
url=request.urlopen(address)
data=url.read()
print(data.decode('UTF-8'))
print()

# 대량의 데이터에서 원하는 정보를 추출하려면.. 값들의 구분이 용이해야 함
# 그래서 등장한.. 파일 형식.. csv(콤마로 값들을 구분하는 방식, 줄바꿈으로 아이템별 구별)
#3] .csv 파일을 읽어서 원하는 정보를 추출하는 기능 구현
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ddd.csv'
url=request.urlopen(address)
data=url.read()
print(data.decode("UTF-8"))
print()

# 데이터를 수집한다는 것은 단순히 데이터 전체를 가져오는 것으로 끝내지 않고
# 그 안에서 원하는 정보를 분리하여 추출할 수 있어야함

# 이름, 나이, 전공, 주소를 각각 분리해야함
#1) 데이터를 줄 단위로 분리... 레코드별 분리
data=data.decode('UTF-8')
lines=data.split('\n')
print('분리된 줄 수:',len(lines))

# 첫번째 줄은 제목 글씨 줄이니 이것만 뽑아서 출력
print('-'*50)
labels=lines[0].split(',') #[name,age,gajor,address]
for label in labels:
    print(label,end='\t')
print()
print('-'*50)

#나머지 학생들의 정보도 반복문으로 출력해보기
for idx in range(1,len(lines)): #1,2,3
    values=lines[idx].split(',')
    for v in values:
        print(v,end='\t\t')
    print()
print('-'*50)

# 웹에 존재하는 대량의 데이터는 이런 식으로 .csvsk .xml 또는 .json과 같은 파일 형식으로 제공함
# 이 파일 형식을 분석(parse)하여 원하는 정보만 뽑아거 분석하는 작업을 해야만 함.
 

from operator import itemgetter

books=[{"name":"sss",'price':18000},{"name":"bbb","price":20000}]
print(min(books,key=itemgetter("price")))