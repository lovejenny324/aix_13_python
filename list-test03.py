names = [] # 빈 리스트 
scores = [] # 빈 리스트 

names.append('홍')
scores.append(80)
names.append('김')
scores.append(90)

# 인덱스로 삭제하기 (del / pop)
print(names)
print(scores)
# del names[1] # 김 삭제
# names.pop(1) # 김 삭제
names.remove("김")
print(names)

# del 키워드 사용할 경우 범위 지정해 리스트 요소를 한꺼번에 삭제 가능

# 리스트.remove(값)

# 모두 삭제하기: clear()

scores.clear()
print('scores=',scores)

##################

arr = [30,50,70,60]
# arr.sort() #오름차순(ascending)
arr.sort(reverse=True) # 내림차순(descending)
print(arr)



