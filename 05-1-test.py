# 인사말
# def hello():
#     print("안녕하세요")
# hello()

# def hello_3times():
#     print("안녕하세요")
#     print("안녕하세요")
#     print("안녕하세요")
# hello_3times()

# def hello_ntimes(n=1,msg="안녕하세요"):
#     for i in range(n):
#         print(msg)
    
# hello_ntimes("방가방가")

# def hello_ntimes(msg="안녕하세요", n=1):
#     for i in range(n):
#         print(msg)
    
# hello_ntimes("방가방가",3)

#hello_ntimes("방가방가",3)
#gugudan(3) -> 3단 구구단 출력
#gugudan() -> 2단 구구단 출력

# def gugudan(n=3):
#     for i in range(1,10):
#         print(f'{n}*{i},{n*i}')
# gugudan()


def gugudan(start, end):
    for dan in range(start, end + 1):       
        for i in range(1, 10):
            print(f"{dan} x {i} = {dan * i}")
        print()  

gugudan(2, 5)        

def gugudan(n, n2=-1):
    if n2==-1:
        for i in range(1, 10):
            print(f'{n} * {i} = {n * i}')
    else: 
        for j in range(n, n2 + 1):
            for i in range(1, 10):
                print(f'{n} * {i} = {n * i}')
            print()  # 단 사이 줄바꿈
gugudan(2, 5)

def gugudan(n, n2=-1):
    if n2 == -1:
        for i in range(1, 10):
            print(f'{n} * {i} = {n * i}')
    else:
        for j in range(n, n2 + 1):
            print(f"{j}단")
            for i in range(1, 10):
                print(f'{j} * {i} = {j * i}')
            print()

gugudan(2, 5)






