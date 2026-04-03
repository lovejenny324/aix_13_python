### 리스트에 요소 추가하기

#로또번호 생성 - 난수 
mylotto = []
import random

mylotto.append(random.randint(1,45))
mylotto.append(random.randint(1,45))
mylotto.append(random.randint(1,45))
mylotto.append(random.randint(1,45))
mylotto.append(random.randint(1,45))
mylotto.append(random.randint(1,45))
print(mylotto)  #중복저장허용,


####
mylotto=[]
import random
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)
r = random.randint(1,45)
if r not in mylotto:
    mylotto.append(r)

print(mylotto)




