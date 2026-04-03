from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

def get_dust(city="서울"):
    city= quote_plus(city)
    url = "https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query=%EB%AF%B8%EC%84%B8%EB%A8%BC%EC%A7%80+"+city
    target = request.urlopen(url) # 접속정보 등록
    soup = BeautifulSoup(target, "html.parser")

    tag = "div.detail_info.lv3 > dl" #미세먼지 오전   / >있으면, lv3 바로 밑의 dl
    dust = soup.select_one(tag).get_text() 
    dust = ' '.join(dust.split())
    # print('dust:',dust)
    dust = dust.split()
    result = {dust[0]: dust[1]}
    # print('result:',result)

    tag = "div.detail_info.lv2 > dl" #미세먼지 오후
    dust = soup.select_one(tag).get_text() 
    dust = ' '.join(dust.split())
    dust = dust.split()
    result [dust[0]] = dust[1]  #{'오후': '보통'}
    print('result:',result)
    return result
    
get_dust()


# print('dust:',list(dust))

