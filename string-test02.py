print("안녕하세요"[1:4]) #녕하세 (시작번호 이상, 끝번호 미만)
print("안녕하세요"[0:2]) #안녕
a = "안녕하세요"
print(a[1:]) #녕하세요
print(a[:3]) #안녕하
print(a[:30]) 
print(a[10:]) # Slicing은 문제 없음
# print(a[5])  #IndexError
print(100) #위에 IndexError가 뜨면 그 아래 코드가 다 실행 안됨.
print(len(a)) #len은 length의 약자.숫자를 출력해서, print가 실행

