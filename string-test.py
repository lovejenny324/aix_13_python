s1 = "abc" # 줄바꿈 없이 같은 줄에 써야함
s2 = 'abc'
s3 = """abc"""
s4 = '''  
강나루 건너서 
밀밭길을
구름에 달 가듯이
가는 나그네 
'''  # 줄 바꿔도 하나의 문자열로 인식
print(s4) 
s2 = "TOM's Bear"
print(s2)
s2= 'TOM\'s Bear'  # back slash (원화표시)
print(s2)
s5 = "홍길동"
s6 = "안녕하세요"
print(s5+" "+s6)  # 공백을 넣고 싶으면, 큰 따옴표를 넣어주면 됨
# print(s5+5) #오류. 이후 코드 동작 안함
print("홍길동"*3)
print(s5 +" "+s5+" "+s5)
print("홍길동 " *3)
print("홍길동"[0]) #홍 
print("홍길동"[1]) #길 
print("홍길동"[2]) #동 
print(s5[0]) #홍
print(s5[1]) #길
print(s5[2]) #동
print(s5[-1]) #동
print(s5[-2]) #길
print(s5[-3]) #홍
print((s5+" ")*3)