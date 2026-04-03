# '''
# 숫자맞추기 게임(UpDown)
# 1~100사이 임의의 숫자를 컴퓨터가 정한것을
# 스무고개형식으로 맞추는 게임
# 출력예시)
# 1번째시도:1~100사이 숫자 입력>> 70
# 낮춰주세요
# 후보숫자>>123456......68 69
# 2번째시도:1~100사이 숫자 입력>> 65
# 높여주세요
# 후보숫자>>61 62 63 64
# 3번째시도:1~100사이 숫자 입력>> 63
# 높여주세요
# 후보숫자>>64
# 정답입니다
# '''

# print("###숫자맞추기게임 v0.1 ###")
# # 1~100사이 임의의 정수를 저장
# import random
# com = random.randint(1,100)
# count=0

# while True:
#     count+=1
#     user = input (f'{count}번째시도:"1~100사이 숫자>>')
#     user = int(user) #글자를 숫자로 변환
#     # 판정
#     if com == user:
#         break # 반복문 종료
#     print("낮춰주세요" if com<user else "높여주세요")

#     if count < 6 and com==user:
#     Print(f"{com}정답입니다.")

# print("정답입니다")

# import random

# com = random.randint(1, 100)
# count = 0


# while True:
#     count += 1
#     user = input(f"{count}번째시도: 1~100사이 숫자>> ")
#     user = int(user)
#     if com == user:
#         print("정답입니다!")
#         break
#     print("낮춰주세요" if com < user else "높여주세요" )

#     if count == 6:
#      print(f"정답은{com} \n 당신은 바보입니까?") 
#      break

# print("###숫자맞추기게임 v0.4 ###")
import random

com = random.randint(1, 100)
count = 0
low = 1
high = 100

while True:
    count += 1
    user = int(input(f"{count}번째시도: 1~100사이 숫자>> "))

    if com == user:
        print("정답입니다!")
        break    
    if com < user:
        print("낮춰주세요")
        high = user - 1
    else:
        print("높여주세요")
        low = user + 1
    print("후보숫자>>", list(range(low,high+1)))


