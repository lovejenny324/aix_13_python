# # # # 188 도전문제 
# import datetime
# 입력 = input("입력:")
# now = datetime.datetime.now()

# if "안녕" in 입력:
#     print ("안녕하세요.")

# elif "몇 시" in 입력:
#     now = datetime.datetime.now()
#     print(f"지금은 {now.hour}시 입니다.")
# else:
#     print("잘 지내?")

# a = int(input("정수를 입력해주세요:"))

# if a % 2 == 0:
#   print(f"{a}은 2로 나누어 떨어지는 숫자입니다.") 
# else:
#   print(f"{a}은 2로 나누어 떨어지는 숫자가 아닙니다.") 

# if a % 3 == 0:
#   print(f"{a}은 3으로 나누어 떨어지는 숫자입니다.") 
# else:
#   print(f"{a}은 3으로 나누어 떨어지는 숫자가 아닙니다.") 

# if a % 4 == 0:
#   print(f"{a}은 4로 나누어 떨어지는 숫자입니다.")
# else:
#   print(f"{a}은 4로 나누어 떨어지는 숫자가 아닙니다.") 

# if a % 5 == 0:
#   print(f"{a}은 5로 나누어 떨어지는 숫자입니다.")
# else:
#   print(f"{a}은 5로 나누어 떨어지는 숫자가 아닙니다.")  

# # # 213p

# list_a = [0,1,2,3,4,5,6,7]

# list_a.extend(list_a)
# print(list_a)
# list_a.append(10)
# print(list_a)
# list_a.insert(3,0)
# print(list_a)
# list_a.remove(3)
# print(list_a)
# list_a.pop(3)
# print(list_a)
# list_a.clear()
# print(list_a)

# # # 214p -2
# numbers = [273,103,5,32,65,9,72,800,99]

# for number in numbers:
#     if number >= 100:
#         print(f"-100이상의 수:",number)
    

# #214p -3 (왼쪽)
# numbers = [273,103,5,32,65,9,72,800,99]

# for number in numbers:
#     if number % 2 == 0 :
#         print(f"{number}는 짝수입니다.")
#     else:
#         print(f"{number}는 홀수입니다.")


# #214p -3 (오른쪽)
# numbers = [273,103,5,32,65,9,72,800,99]
# for number in numbers:
#     print(number,"는", len(str(number)),"자릿수입니다.")

# #215p -4       
       
# numbers = [1,2,3,4,5,6,7,8,9]
# output = [[],[],[]]

# for number in numbers:
#     output[(number+2)%3].append(number)
# print(output)

# #215p-5

# numbers = [1,2,3,4,5,6,7,8,9]

# for i in range(0, len(numbers) // 2):
#     j = (i * 2)+1
#     print(f"i={i},j={j}")
#     numbers[j] = numbers[j]**2

# print(numbers)

# 변수 = 10
# print(변수)
# 변수 = 20
# print(변수)
# 변수 = 30
# print(변수)

# for i in [10,20,30]:
#  print(i)

# for i in [10,20,30]:
#  print(i)
#  print("-------")

# print("++++")
# for i in [10,20,30]:
#  print(i)

# for i in [1,2,3,4]:
#  print("-------")

# list = [100,200,300]

# for i in list:
#    print(f'부가세 포함 가격= {i+10}')

# list = ["김밥","라면","튀김"]
# for i in list:
#  print(f'오늘의 메뉴:{i}')

#  list = ["SK하이닉스", "삼성전자", "LG전자"]
#  for i in list:
#   j=len(i)
#   print(j)

# list = ['dog','cat','parrot']
# j = len(list)
# for i in list:
#  print(f'{i} {j}')

# list = ['dog','cat','parrot']

# for i in list:
#  print(i[0])


# list = [1,2,3]
# for i in list:
#  print(f'3x{i}={3*i}')

# list = ["가","나", "다", "라"]
# a = list[1:]
# for i in a:
#  print(i)

# list = ["가","나", "다", "라"]
# for i in list[1:]:
#  print(i)

# 161.

# for i in range(1,100):
#  print(i)

# for i in range(2002,2051, 4):
#  print(i)

# for i in range(3,31):
#  if i%3==0:
#   print(i)

# for i in range(3,31,3):
#  print(i)

# for i in range(100):
#  print(99-i)

# for i in range(10):
#  print(i/10)

# for i in range(1,10):
#  print(f'3*{i}={3*i}')

# hab=0
# for i in range(1,11):
#  hab += i
# print('합', hab)

# result = 1
# for i in range(1,11):
#  result*= i
# print(result)

# price_list = [32100, 32150, 32000, 32500]
# for i in range(4):
#  print(price_list[i])

# my_list = ["가", "나", "다", "라"]
# for i in range(len(my_list)-1):
#   print(my_list[len(my_list)-1-i], my_list[len(my_list)-2-i])

# stock = [["시가",100,200,300],["종가",80,210,330]]
# print (stock)

# stock = {"시가": [100,200,300], "종가":[80,210,330]}
# print (stock)


# stock = {"10/10":[80,110,70,90],"10/11": [210,310,190,200]}
# print (stock)

# apart = [ [101, 102], [201, 202], [301, 302] ]
# # for row in apart:
# #   for col in row:
# #     print(col, "호")

# for row in apart[::-1]:
#   for col in row[::-1]:
#     print(col, "호")
# print("-"*5)

data = [
    [ 2000,  3050,  2050,  1980],
    [ 7500,  2050,  2050,  1980],
    [15450, 15050, 15550, 14900]
]

result = []
for line in data:
    sub = []
    for column in line:
      sub.append(column*1.00014)
    result.append(sub)
print(result)

