# def print_n_times(n,*values):
#     for i in range(n):
#        for value in values:
#            print(value)

# print_n_times(3, "안녕하세요", "즐거운", "파이썬 프로그래밍")
# print_n_times(3, 10, 30, 50, 70)

# ### 기본 매개변수가 가변 매개변수보다 앞에 올 때
# def print_n_times(*values,n=3):
#     for i in range(n):
#         for value in values:
#             print(value)
#         print()
#     # return None # 리턴 기본값은 None 이기 때문에, None 글자도 생략  
# ans=print_n_times( "안녕하세요", "즐거운", "파이썬 프로그래밍",3) # 3도 위치매개변수로 인식 해, 함께 출력됨.
# print_n_times("안녕하세요", "즐거운", "파이썬 프로그래밍",n=3)
# # print_n_times(n=3,"안녕하세요", "즐거운", "파이썬 프로그래밍") # 위치 매개변수 앞에 키워드 매개변수를 지정하면 안됨. 순서 중요

# print('ans',ans)

# def return_test(): 
#     return 100
# value = return_test()
# print(value)

# greeting(이름) > 출력: 안녕하세요 이름님

# ans=greeting("홍길동") #안녕하세요 홍길동님

def greeting(name):
    return "안녕하세요"+name+"님"

ans=greeting("홍길동") #안녕하세요 홍길동님
print(ans)

# 입력받은 숫자들의 평균을 반환하는 함수

# ans = calc_avg(10,20,40,50)
# ans = calc_avg(10,20)

# def calc_avg(*values):
#     if len(values) == 0:
#         return 0
#     return sum(values) / len(values)
    
# ans = calc_avg(10,20,40,50)
# print(ans)
# ans = calc_avg(10,20)
# print(ans)

# def calc_avg(*values):
#     return sum(values) / len(values)
    
# ans = calc_avg(10,20,40,50)
# print(ans)
# ans = calc_avg(10,20)
# print(ans)

# 점수를 입력받아 학점을 반환하는 함수를 작성하시오. get_grade()
# """
# 90이상 -> A 반환
# 80이상 -> B 반환
# 70이상 -> C 반환
# 나머지 -> F 반환
# """

# def get_grades(v):
#     if v >= 90:  return "A"
#     if v >= 80:  return "B"
#     if v >= 70:  return "C"
#     return "F"

# ans=get_grades(95)
# print(ans)


# # 가위, 바위, 보 중 하나를 임의로 반환하는 함수
# # 이름 : get_gbb()
# ## 사용예시

    
# import random

# def get_gbb():

#   choices = ['가위', '바위', '보']
#   return random.choice(choices)

# ans=get_gbb()
# print(ans)


# def get_gbb():
#     import random
#     r = random.randint(0,2)
#     arr = '가위,바위,보'.split(',')
#     return arr[r]

# ans=get_gbb()
# print(ans)

def fac(n):
    if n==0:
        return 1
    return n * fac(n-1)


ans=fac(3)
print('fac(3)=',ans)



