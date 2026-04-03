t1 = (1,3,5)
print(t1)
print(t1[1]) #3
# t1[1]=4 #오류. 튜플은 변경 불가
t2 = [3]
print(type(t2)) #list
t2 = (3)
print(type(t2)) #int
t2 = (3,)
print(type(t2)) #tuple

[a,b]=[10,20]
(c,d)=(10,20)

# 학생들의 점수를 입력받아 총점과 평균을 계산

def calc_total_avg(*values):
    total = 0
    avg = 0
    total = sum(values)
    avg = total//len(values)
    return total, avg  # ( )괄호가 생략되어 있음 

ans = calc_total_avg(10,30,50)
print("total=",ans[0]) # total
print("avg=",ans[1])   # average

#########
def calc_total_avg(*values):
    total = 0
    avg = 0
    total = sum(values)
    avg = total//len(values)
    return total, avg  # ( )괄호가 생략되어 있음 , [ ] 대괄호도 됨. *리스트와 튜플은 순서대로 처리(순서가 보장)되는 특징이 있기 때문. 
                       #그래서 생략해서 씀

t , a = calc_total_avg(10,30,50) # 함수 밖의 return값은 다른 함수로 인식
print("total=",t) # total
print("avg=",a)   # average

a,b=10,20
print(a,b)
a,b=b,a
print(a,b)

print(calc_total_avg) #함수를 만들면 함수에 대한 변수도 생성됨. 함수의 실제 코드의 위치가 프린트 됨
# func는 함수의 위치를

def print_func(fn):
    fn(); fn(); fn() #코드를 여러개 이어서 쓸 때, ;(세미콜론) 이용
def hello():
    print("HELLO")
print_func(hello)