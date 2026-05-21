# 외부 모듈 - 개발자나 업체에서 특정 기능들을 미리 작성해 제공한 라이브러리
# 파이썬 개발 환경을 구축할 때 자동으로 설치되지않음..
# 사용하려면 사전에 졀도의 다운로드 및 설치작업이 필요..

# 이런 외부 모듈은 PyPI라는 파이썬 중앙 저장소 서버에 등록되어 제공됨
# 이 서버에서 모듈을 본인 PC로 다운로드 및 설치를 쉽게 해주는 CLI 프로그램이 있음.
# 이 모듈 설치 프로그램이 pip(package(=module) installer for python)
# pip는 파이썬 개발 환경 구축할 때 이미 함께 설치되어 있음.

# pip를 이용해 외부모듈을 설치하고 사용하는 맛보기 실습해보기(정식 수업은 python 2부)
# 외부모듈들 중 많이 사용하는 모듈 :requests, BeautifulSoup, numpy, pandas, matplotlib, selenium....

#1. requests -- 서버데이터를 읽고 쓰는 기능 모듈 [urllib보다 고수준 모듈(자동화된 게 많음)--예외처리, 디코딩 쿠키, 세션, 파일 업로드, JSON 형식 처리 등을 자동으로 편하게 수행해줌]

#2) 가장 먼저. requests 모듈을 다운로드 및 설치
# -- pip는 CLI 프로그램이라서 터미널 or CMD 창에서 명령어로 설치하는 프로그램
# -- 그래서 터미널을 실행하고 아래 명령어를 쓰면 다운로드 및 설치가 알아서 됨.
# -- pop install 모듈명

# pip install requests

#2) 모듈 사용
import requests

#3) 아주 쉽게 서버의 텍스트문서 읽어오기
# requests.get('서버 주소URL')
response=requests.get('https://raw.githubusercontent.com/kitesoft2058/python-request-test/refs/heads/main/aaa.txt')
#response는 글씨 데이터가 아니라.. 응답된 데이터와 상태값을 가진 객체
print(response.status_code) #서버의 응답결과에 대한 상태값 [200 ok, 404 Not Found, 403 권한 없음]
print(response.text) #응답된 글씨 데이터..한글 인코딩이 자동으로 됨.
print()

#4) 대량의 데이터를 구분하기 용이하도록 데이터를 작성하는 파일형식 3가지(CSV,XML,JSON)중 요즘 가장 선호하는 JSON 파일형식을 쉽게 분석해줌
response2=requests.get('https://raw.githubusercontent.com/kitesoft2058/python-request-test/refs/heads/main/hhh.json')
print(response2.status_code)
print(response2.text)
print()

#원하는 데이터를 추출해야함. 이를 parse라고 부름
#응답된 JSON데이터를 Python의 Dictionary로 변환해주면 식별자 key를 쉽게 취득가능
print(type(response2.text))
data_dict=response2.json() #'str'===>'dict'
print(type(data_dict))

# dictionary 타입이기에 식별자로 원하는 값을 가져올 수 있음.
print(data_dict["data_title"])
print(data_dict["total_count"])
print()
#------------------------------------

#3)인터넷에 공개된 이미지의 URL만 주면 다운로드해주는(내 컴퓨터에 이미지 파일로 저장된다는 것) 프로그램
address='https://cdn.pixabay.com/photo/2026/04/21/15/18/15-18-52-495_1280.jpg'
response3=requests.get(address)
print(response3.status_code)
# print(response3.text) 픽셀 데이터(2진수값)을 글씨로 읽으려 하니.. 깨짐
# print(response3.content) #2진수(바이너리) 데이터로 읽어옴. 2진수는 값이 너무 길게 표기되어 터미널엔 16진수로 변환된 값이 출력됨
print()

# 위 바이너리로 된 이미지 데이터를 파일 저장 기능을 이용해 파일로 저장하기(==쓰기;W)
file=open('Projects/download/aaa.jpg','wb') #write binary mode
file.write(response3.content) #바이너리 데이터를 파일에 쓰면.. 이게 이미지 파일 저장
file.close()
print('파일 다운로드 성공')
#---------------------------

# 다운로드 받은 이미지 데이터를 'aaa.jpg'라는 이름으로 저장하면 덮어쓰기 됨
# 그래서 보통 다운로드 할 때, 겹치지 않는 이름을 사용
# 방법1) 날짜를 이용하는 방법 'IMG_20260515111042.jpg' 2026-05-15 11:10:42 시간으로 만든 파일명
# 방법2) 원본파일명(1), 원본파일명(2)...[이건 2부 수업에서 소개]

# address= input('다운로드하고싶은 이미지 URL 입력 : ')
address='https://cdn.pixabay.com/photo/2026/04/21/15/18/15-18-52-495_1280.jpg'
response4=requests.get(address)

#날짜를 이용해 중복되지 않는 파일명 만들기
# file_name='파일경로/파일명.jpg or png'jpg는 png로 받아도 안깨지는데, png는 jpg로 받으면 깨짐(png가 용량이 더 큼)
import datetime
now_data=str(datetime.datetime.now())
#windows는 경로에 특수문자가 있으면 에러..-:.띄어쓰기.. 모두 제거
now_data= now_data.replace('-','')
now_data= now_data.replace(':','')
now_data= now_data.replace('.','')
now_data= now_data.replace(' ','')
file_name='Projects/download/' + now_data +'.png' 
print(file_name)
file=open(file_name,'wb') #write binary mode
file.write(response4.content) #바이너리 데이터
file.close()

#--------------------------------------

# OPEN API처럼 데이터를 제공해주는 경우도 있지만..
# 필요한 데이터가 OPEN AI로 제공되지 않는 경우도 있음.
# 보통 이럴 땐 웹 페이지의 내용을 그대로 읽어와서 그 안에서 데이터를 추출
# 이를 웹 스크래핑 or 웹 크롤링 이라고 부름.. 정식 수업은 2부 ㄱ

# 이번 시간에는 웹 페이지(문서) 데이터를 읽어오는 맛보기 ㄱ
# 웹 페이지(문서)는 HTML이라는 언어로 만들어져 있음.

# 웹 수업시간에 정식으로 소개예정
# 이번에 맛보기로 HTML을 작성해 보면서 웹페이지를 만드는 모습 경험하고
# 그 안에서 정보 추출해보기

# 웹 페이지 만드는 연습 - [web-test] 폴더 만들어.html 문서를 작성해보기 (.html .css .js)

# HTML에서 원하는 정보 추출 실습

#예제1) 아주 간단한 HTML 페이지 분석
response5=requests.get('https://mbca2025aix.dothome.co.kr')
print(response5.text)
print()

# 읽어온 HTML 태그를 구별하여 원하는 정보를 추출하는 행위를 parse라고 함
# HTML 태그를 쉽게 해독해주는 외부모듈 사용 BeautifulSoup

# BeautifulSoup 모듈도 외부모듈이라서 다운로드 및 설치 필요 (pip install beautifulsoup4)

# BeautifulSoup(BS) 모듈 사용
from bs4 import BeautifulSoup

# HTML을 피싱하기 위해 위 응답된 HTML 데이터를 BeautifulSoup객체에게 연결해주기
soup= BeautifulSoup(response5.text,'html.parser')

# soup를 이용해 원하는 정보를 추출
#<p>요소 찾아오기
ps=soup.select('p') #웹문서에서 모든 'p'요소를 찾아서 리스트로 제공
print('p요소의 개수:',len(ps))

#p요소들의 개수만큼 반복하면서 .. 그 안에 써있는 글씨 출력
for p in ps:
    print('p요소의 글씨 :',p.string)

# 이미지 요소를 찾아서 src 속성의 값을 추출해 출력 (id를 이용해)
print('이미지 경로:',soup.select_one('#aa').get('src'))
print()

#예제2) 실사례..오늘의 코스피지수 (네이버 웹페이지 정보 추출)
response6=requests.get('https://finance.naver.com/sise/sise_index.naver?code=KOSPI')
print(response6.text)

# BeautifulSoup로 읽어온 웹페이지에서 원하는 정보를 코스피 지수를 추출
soup=BeautifulSoup(response6.text,'html.parser')
element=soup.select_one('#now_value')
print('지금의 코스피 지수:',element.string)

