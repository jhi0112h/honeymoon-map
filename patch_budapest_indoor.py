import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s

G=lambda q:"https://www.google.com/maps/search/?api=1&query="+q.replace(' ','%20')
new=[
 {"k":"b-westend","n":"웨스트엔드 시티 센터 (쇼핑몰)","en":"WestEnd City Center","c":"sight","a":"페스트 (뉴가티역 옆)","lat":47.5136,"lng":19.0592,
  "t":"부다페스트 대표 대형 쇼핑몰 · 실내 쇼핑 · SPA 브랜드·나이키·레고·슈퍼·푸드코트",
  "tip":"Váci út 1-3, 뉴가티역 바로 옆 (M3 뉴가티역) · 매장 대략 10:00~21:00, 일 ~19:00 (매장마다 다름, 공식 westend.hu 확인) · 짐 보관 서비스 있음 (9~20시) · 미스터 리 한인마트 도보 약 5분",
  "links":[{"t":"공식","u":"https://westend.hu/en"},{"t":"구글 지도","u":G("WestEnd City Center Budapest")}],"w":"WestEnd City Center"},
 {"k":"b-parisi","n":"파리지 우드바르 (실내 아케이드)","en":"Párisi Udvar Ferenciek tere","c":"cafe","a":"페스트 (페렌치에크 광장)","lat":47.4930,"lng":19.0555,
  "t":"1913년 아르누보 아케이드 · 화려한 유리 돔 · 지금은 하얏트 호텔 · 1층 아케이드·카페 구경 가능",
  "tip":"Ferenciek tere 10 (M3 페렌치에크 광장역) · 1층 아케이드와 파리지 패시지 카페는 일반인도 들어갈 수 있음 (카페 약 8:00~18:30, 확인 필요) · 커피 한 잔 하며 보는 게 가장 자연스러움 · 위층은 투숙객만",
  "links":[{"t":"카페 (하얏트)","u":"https://www.hyatt.com/en-US/hotel/hungary/parisi-udvar-hotel/budub/dining"},{"t":"구글 지도","u":G("Párisi Udvar Hotel Budapest")}],"w":"Párisi Udvar Ferenciek tere"},
 {"k":"b-vaci","n":"바치 거리 (쇼핑 거리)","en":"Váci utca Budapest","c":"sight","a":"페스트 중심","lat":47.4935,"lng":19.0530,
  "t":"부다페스트 대표 쇼핑 거리 · 브랜드 매장·기념품 · 뵈뢰슈머르티 광장까지 이어짐",
  "tip":"페렌치에크 광장 ~ 뵈뢰슈머르티 광장 구간이 중심 · 추우면 매장 들어가며 천천히",
  "links":[{"t":"구글 지도","u":G("Váci utca Budapest")}],"w":"Váci utca Budapest"},
]
for p in new: assert not any(q['k']==p['k'] for q in P)
i=[p['k'] for p in P].index('b-vorosmarty')+1
P[i:i]=new

def day(d): return [x for x in I if x['d']==d][0]
S=lambda t,k,n,opt=False: dict(time=t,k=k,note=n,**({'opt':True} if opt else {}))

# 12/17: drop shoes, more time at basilica
d=day('12/17'); st=d['stops']
st[:]=[x for x in st if x['k']!='b-shoes']
for x in st:
    if x['k']=='b-parliament': x['time']='10:15'; x['note']='외관 사진 · 코슈트 광장에서 정면 (실내 투어는 매진으로 안 감) · 10:40엔 대성당으로 (도보 약 15분)'
    if x['k']=='b-basilica': x['time']='10:55'; x['note']='성당 내부 + 돔 전망대 (실내·엘리베이터) · 11:45엔 나서기'
d['title']='국회의사당 · 대성당 · 온천 · 대성당 마켓 (10시 시작)'

# 12/18: no central market / liberty / gellert -> indoor shopping
d=day('12/18'); st={x['k']:x for x in d['stops']}
lunch=st['b-kbunsik']; lunch['time']='12:00'; lunch['note']='점심 (한식 분식: 양념치킨·떡볶이·김밥) · 도하니에서 도보 약 15분 · 13:00엔 출발'
d['stops']=[
 st['b-hotel'] if st['b-hotel']['time']=='10:00' else S('10:00','b-hotel','출발'),
 S('10:20','b-dohany','10시 개장 · 금요일은 14시에 닫아서 오전에 · 11:40엔 나서기',True),
 lunch,
 S('13:15','b-parisi','화려한 유리 돔 아케이드 · 파리지 패시지 카페에서 커피·디저트 (K-분식에서 도보 약 12분)'),
 S('14:15','b-vaci','바치 거리 브랜드 매장·기념품 쇼핑 (실내 매장 위주)'),
 S('15:45','b-vorosmarty','크리스마스 마켓 · 해 질 무렵(15:55) 조명 켜짐 · 16:30엔 출발'),
 S('17:00','b-hotel','숙소에서 쇼핑백 두고 휴식 · 뵈뢰슈머르티역 M1 → 데아크역 M2 → 버차니 광장 (약 15분) · 17:40 출발'),
 [x for x in d['stops'] if x['k']=='b-borkonyha'][0],
 st['b-cruise'],
 [x for x in d['stops'] if x['time']=='21:50'][0]]
d['title']='도하니 · 실내 아케이드·바치 거리 쇼핑 · 저녁 외식 · 야경 크루즈 (10시 시작)'

# 12/19: replace 2nd basilica market with WestEnd
d=day('12/19'); st=d['stops']
for j,x in enumerate(st):
    if x['k']=='b-gerbeaud': x['note']='아침 · 케이크 (분위기 위주, 가격은 높은 편) · 11:00엔 출발'
    if x['k']=='b-xm-basilica':
        st[j]=S('11:15','b-westend','실내 쇼핑몰 · 데아크역에서 M3 두 정거장 뉴가티역 (약 10분) · 12:15엔 출발')
    if x['k']=='b-bamba': x['note']='점심 (버거) · 뉴가티역 M3 → 데아크역 (약 10분) · 13:45엔 출발'
d['title']='제르보 · 웨스트엔드 쇼핑 · 출국'

save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
for dd in I:
    if dd['d'] in ('12/17','12/18','12/19'):
        print(dd['d'],[ (x['time'],x['k']) for x in dd['stops']])
