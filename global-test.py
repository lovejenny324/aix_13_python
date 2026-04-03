age = 3


def p():    
    global age  # global(함수 밖의 영역을 지칭) 을 쓰면 함수 밖에 있는 age 변수를 불러옴
    age = 5   # 함수 안에서 정의한 변수는 함수 내에서만 적용 (함수 안의 영역: local)
    print('age', age)
p()
print('age2', age)

