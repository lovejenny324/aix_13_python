# file = open("basic.txt","a")   #덮어쓰고 싶으면, "w" 하고, 숫자
# # w (새로쓰기 모드) a (뒤에 이어 쓰기) r (읽기모드)
# file.write(".\n") #줄바꿈
# file.write("헬로 파이썬 프로그래밍 4")
# input('엔터키 누르세요')
# file.close()
# print('end')

#with open (파일 자동으로 close)
with open("basic.txt","a") as file:
    file.write(".\n") 
    file.write("헬로 파이썬 프로그래밍 4")
    file.writelines
print('end')