from urllib import request
from bs4 import BeautifulSoup
from urllib.parse import quote_plus

#도시이름 입력

# city =  "서울" 
# city = quote_plus(city)
def get_weather(city="서울"):
    city = quote_plus(city)
    url = "https://search.naver.com/search.naver?where=nexearch&sm=top_sug.pre&fbm=0&acr=2&acq=%EC%9D%BC%EA%B8%B0&qdt=0&ie=utf8&query=%EC%9D%BC%EA%B8%B0%EC%98%88%EB%B3%B4+"+city
    target = request.urlopen(url) # 접속정보 등록
    soup = BeautifulSoup(target, "html.parser")

    tag = "div.temperature_text" #온도
    mytemp = soup.select_one(tag).get_text().strip() #공백이 많음
    
    tag = "div.temperature_info" #습도, 날씨, 풍량
    #포함한 모든 글자 추출
    temp = soup.select_one(tag).get_text() #공백이 많음
    temp = temp.strip() #앞뒤공백 삭제
    temp = ' '.join(temp.split()) #모든 공백을 1개 공백으로 압축
    temp = temp.split()
    #1,2,3,7,8,9번째 정보만 뽑아내보자
    return {
        'temp':mytemp,
        'yestd':temp[1]+" "+temp[2], #어제보다
        'weather':temp[3], #날씨
        'humd':temp[7], #습도
        'windd':temp[8], #풍향
        'winds':temp[9], #풍속
    }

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
    # print('result:',result)
    return result


if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 실행, 다른 파일에서 import하면 실행 안됨
    city = '수원'
    ans = get_weather(city)
    print(f'{city} 온도는 {ans['temp']}')
    ans = get_dust(city)
    print(f'{city} 오전 미세먼지는 {ans['오후']}')
# print('__name__',__name__)