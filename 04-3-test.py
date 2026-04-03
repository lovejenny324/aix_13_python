print(range(3))
print(list(range(3)))
print(range(1,46))
print(list(range(1,46)))
print(list(range(1,46,5)))
print(list(range(5,1,-1))) #[5, 4, 3, 2]

#3단 구구단
# 3*1=3
# 3*2=6

# for i in range(1,10):
#     print(f'3*{i}={3*i}')
  
# dan=4
# for i in range(1,10):
#     print(f'{dan}*{i}={dan*i}')


# # 구구단
# 2*1=2
# ...
# 3*1=3
# ...
# 9*1=9

# for i in range(2,10):
#     for j in range(1,10):
#         print(f'{i}*{j}={i*j}')

# i = 0
# while i<3:  # i가 3보다 작은 동안 실행
#     print(f'i={i}')
#     # i += 1 # 생략하면 무한반복  => Ctrl+c로 종료
# print(f'while end i={i}')
# print('end')

# i=0
# while i<10: 
#     print(f'i={i}')
#     i += 1
#     if i == 2 :
#         break

numbers = [5,15,6,20,7,25]

for number in numbers:
    if number < 10:
       continue
    print(number)


