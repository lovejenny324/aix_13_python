print(10==100) # False 에서 맨 앞자 대문자
print(10!=100) # True 에서 맨 앞자 대문자
print(10<100)
print(10>100)
print(10>=100)
a ="가방"
b ="하마"
print(a == b)
print(a < b) # 글자의 순서.사전순 (True)
print(a > b) # False 
c=35
print(10 < c < 30) # True
print(10 < c < 20) # False

if c < 30:  # 엔터 하면, 아랫 줄에 4칸 자동 공백 생김
    print ("c는 30보다 작음")    # 조건을 만족하지 않으면, 즉, False일때는 END만 출력
    print ("c는 30보다 작음")    # 조건을 만족하지 않으면, 즉, False일때는 END만 출력    
else:
    print ("c는 30보다 큼")     
    print ("c는 30보다 큼")    # 들여쓰기도 같아야 함. 다르면 들여쓰기 error
print("END")    

score = 95
grade = "" # 비워둠
if score >= 90: 
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"    
print(f"{score}의 학점은 {grade}")

c=35
if not c < 30:  
    print ("c는 30보다 작음")    
    print ("c는 30보다 작음")   
else:
    print ("c는 30보다 큼")     
    print ("c는 30보다 큼")   
print("END")    

score = 78

if score <= 100 and score >= 90: 
    grade = "A"
elif score <= 89 and score >= 80:
    grade = "B"
else:
    grade = "F"    
print(f"{score}의 학점은 {grade}")