ans = input("나이를 입력하세요>>")
print(f"/{ans}/")
ans = ans.strip() #공백글자 삭제
if ans : #공백이면 False
    # print(f"입력값은 {ans}")
    pass # 아무런 일도 안 시키는 코드 (정상 입력시 아무것도 안함)
else:
    print("입력안함")

