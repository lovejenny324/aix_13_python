from urllib import request
from bs4 import BeautifulSoup

def get_stock():
    url = "https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query=%EC%82%BC%EC%84%B1%EC%A0%84%EC%9E%90+%EC%A3%BC%EA%B0%80&ackey=a0j5y6xt"
    target = request.urlopen(url) 
    soup = BeautifulSoup(target, "html.parser")

    tag = "a._target" 
    stock = soup.select_one(tag).get_text()
    stock = ' '.join(stock.split())
    stock = stock.split()
    result = stock[0:]
    print('삼성전자:',result)
    return stock
get_stock()




# print('삼성전자 주가:',stock)

