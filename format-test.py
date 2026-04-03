# 구구단출력 - 3단
# 3 * 1 = 3
# 3 * 2 = 6
dan = 3
print("{}*{}={}".format(dan,1,dan*1)) # 중괄호 포함한 문자열 뒤에 마침표 찍고 format()함수 사용....
print("{}*{:5d}={}".format(dan,1,dan*1)) 
print("{}*{:05d}={}".format(dan,1,dan*1)) 

print("Hello python 프로그래밍".upper())  #모두 대문자로
print("Hello python 프로그래밍".lower())  #모두 소문자로

# strip 공백제거 lstrip 왼쪽공백제거 rstrip 오른쪽 공백제거

a = """
    헬로 파이썬 프로그래밍            
"""
print(a.strip()+"/")   #공백제거 "/"로 뒷쪽 공백 확인 
print("안녕123".isalnum()) #True
print("안녕 123".isalnum()) #False (공백도 글자로 인식하므로)

print("abc abc programming".find("ab")) # 0부터 시작
print("abc abc programming".find("bc")) # 1부터 시작 
print("abc abc programming".find("BC")) # 대문자 못 읽어, -1'
print("abc abc programming".find("bc",2)) #5부터 시작
print("abc abc programming".find("bc",6)) # -1 (6부터 시작하면 b가 없기 때문에 false)

a = "안녕하세요"
print("안녕" in a) #True
print("잘자" in a) #False

b = "홍,김,박,강".split(",")   # list ['홍', '김', '박', '강']
print(b)

b = "100,200,300,200".split(",")  #  ['100', '200', '300', '200']
print(b)
print(int(b[0])) #숫자  100
print(b[0]) #문자  100
print(int(b[0])+int(b[1])) #숫자   300
print(b[0] + b[1]) #문자 '100' + '200' =>  100200
#합과 평균
total = 0 
mean = 0
total = int(b[0])+int(b[1])+int(b[2])+int(b[3])
print("total={}".format(total))     #total=800
print("Average={}".format(total/4)) #Average=200
print("total="+str(total)) 

print(f"total={total}")  #숫자, 문자 상관없이 외부의 변수이름 그대로 사용 가능
print(f"평균={total/4}")  #숫자, 문자 상관없이 외부의 변수이름 그대로 사용 가능

# 구구단 3단
dan = 3
print(f"{dan}*{1} = {dan*1}") #3
print(f"{dan}*{2} = {dan*2}") #6
print(f"{dan}*{3} = {dan*3}") #9

# 생년을 입력받아 나이를 계산해서 출력하기
year = input("태어난해 4자리를 입력하세요")
age = 2026 - int(year) 
print(f"당신은 {age}살 입니다")








