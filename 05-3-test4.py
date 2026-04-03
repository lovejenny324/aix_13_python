### map
# def power(item):
#     return item*item

# list1=[1,2,3,]
# r1=map(power,list1)
# print(type(r1))
# print(r1)
# print(list(r1))


# list1=[1,2,3,]
# r1=map(power,list1)
# list2='10,20,30'.split(",")
# print(list2) #['10','20','30']
# list3 = [int(i) for i in list2] #리스트 내포를 이용하여 문자를 숫자로 
# print(list3)
# def to_int(c):
#     return int(c)
# r2=map(to_int,list2)
# print(list(r2))

### filter

# def under_3(item):
#     return item<3

# list_input_a=[1,2,3,4,5]
# output_b=filter(under_3,list_input_a)
# print(list(output_b))


list1= [1,2,3,]

#짝수만 추출
list4 = [i for i in list1 if i%2==0]

list4 = []
for i in list1:
    if 1%2==0:
        list4.append(i)

def only_even(i):  #짝수
    return i%2==0

list4=filter(only_even,list1)  # 짝수 even, 홀수 odd
print(type(list4))
print(list(list4))

names='홍길동,김길동,박길동'.split(',')

#김씨만 추출
def only_kim(names):
    return '김' in names

kims = filter(only_kim, names)
print(list(kims))

# 이 식도 맞음
names='홍길동,김길동,박길동'.split(',')
def only_kim(n):
    return n[0] == '김'

kims = filter(only_kim, names)
print(list(kims))

# 람다  lambda 매개변수 : 리턴값
# 이전 코드를 람다로 변경

power = lambda x: x*x
print(power(3))
map(power,[1,3,5])

# 인라인 람다
print(list(map(lambda x: x*x,[1,3,5])))


