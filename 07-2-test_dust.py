from urllib import request
from bs4 import BeautifulSoup

url = "https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+%EC%84%9C%EC%9A%B8&ackey=14ppemvj"
target = request.urlopen(url) # 접속정보 등록
soup = BeautifulSoup(target, "html.parser")

tag = "div.detail_info.lv3 > dl" #미세먼지 오전   / >있으면, lv3 바로 밑의 dl
dust = soup.select_one(tag).get_text() 
dust = ' '.join(dust.split())
print('dust:',dust)


tag = "div.detail_info.lv2 > dl" #미세먼지 오후
dust = soup.select_one(tag).get_text() 
dust = ' '.join(dust.split())
print('dust:',dust)

# print('dust:',list(dust))

