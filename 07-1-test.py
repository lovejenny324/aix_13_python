from urllib import request
target = request.urlopen("https://www.naver.com/")
output = target.read() # 이 때 실제 접속해서 text 결과를 받아옴
print(output)
