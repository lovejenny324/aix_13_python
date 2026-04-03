from urllib import request
from bs4 import BeautifulSoup

# 환율 추출 함수만들기

def get_currency(name): 
    url = "https://search.naver.com/search.naver?sm=tab_hty.top&where=nexearch&ssc=tab.nx.all&query=%ED%99%98%EC%9C%A8"
    
    target = request.urlopen(url) 
    soup = BeautifulSoup(target, "html.parser")

    if name == "달러":
        tag = "div.market_index span.value"
        exchange_tag = soup.select_one(tag)

        if exchange_tag:
            exchange = exchange_tag.get_text().strip()
            return exchange + "원"
    
    return "지원하지 않는 통화"
ans = get_currency("달러")
print(ans) 
