# 12/14 빈: 강풍·비 → 실내 위주로 오후 재조정 (점심은 미술사 박물관 돔 카페, 야외 마켓 축소, 보티프 성당 라이트쇼 선택)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
if not any(p['k']=='v-votiv' for p in P):
    i=[j for j,p in enumerate(P) if p['k']=='v-rathaus'][0]
    P.insert(i,{"k":"v-votiv","n":"보티프 성당 라이트쇼 (Light of Creation)","en":"Votivkirche Light of Creation","c":"night","a":"쇼텐토어 (9구)","lat":48.2155,"lng":16.3588,
     "t":"성당 안 30분 몰입형 라이트쇼 · 17:00·18:30·20:00·21:30 · 1인 €24~28",
     "tip":"Rooseveltplatz. 시간 지정 예매 필수 (Fever, 환불 불가) · 12/14 17:00·18:30 매진, 20:00·21:30 남음 (12/13 확인) · 시청 광장에서 도보 5분, 트램 D 쇼텐토어",
     "links":[{"t":"Fever 예매","u":"https://feverup.com/m/433263/en"}],
     "w":"Votivkirche"})
for p in P:
    if p['k']=='v-khm': p['t']='12/14 11:30 시간 지정 티켓 (예약 완료) · 브뤼헐·페르메이르 · 돔 아래 카페에서 점심'
    if p['k']=='v-yori': p['t']='비빔밥 등 한식 · 구시가 (12/14 점심은 비 때문에 미술사 박물관 카페로 변경)'
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]; assert ks[2]=='v-khm' and ks[-1]=='v-hotel'
        d['title']='벨베데레 · 미술사 박물관 · 구시가 (비·강풍 → 실내 위주)'
        d['stops']=st[:2]+[
         S('11:30','v-khm','11:30 시간 지정 티켓 (예약 완료) · 브뤼헐 방·페르메이르 · 12:30쯤 돔 아래 카페에서 그대로 점심 (주방 16:30까지) · 13:20엔 나서기'),
         S('13:30','v-stephan','박물관 앞 폴크스테아터역 U3 → 슈테판플라츠역 (지하로 이동, 약 10분) · 대성당 내부'),
         S('14:15','v-leporello','1유로 랜덤 엽서 자판기 (대성당에서 도보 1분)'),
         S('14:35','v-peterskirche','그라벤 거리 따라 도보 3분 · 15:00 무료 오르간 연주 · 일찍 가서 자리 잡기'),
         S('15:30','v-demel','콜마르크트 따라 도보 5분 · 케이크 디저트 · 제과 공방 구경 · 실내에서 쉬기'),
         S('16:30','v-hofburg','데멜 바로 옆 미하엘 광장 · 비 오면 시시 박물관·황제 아파트 (실내, 유료) 관람 · 안뜰 산책은 날씨 보고',True),
         S('17:30','v-manner','U3 헤렌가세 → 슈테판플라츠 1정거장 (또는 도보 7분) · 마너 매장 기념품'),
         S('17:45','v-zanoni','젤라또 (마너에서 도보 3분, 실내 좌석)'),
         S('18:15','v-hbf','슈테판플라츠역 U1 → 중앙역 (약 6분, 지하) · 쇼핑몰(BahnhofCity) 마트 장보기'),
         S('18:45','v-hotel','숙소에서 저녁 · 쉬기 · 벨베데레 마켓·암 호프 마켓·그라벤 야경은 날씨 때문에 제외 (비 그치면 벨베데레 마켓은 숙소에서 도보 10분)'),
         S('20:00','v-votiv','선택 · 실내 라이트쇼 30분 (예매 필요, 20:00·21:30 남음) · 중앙역에서 트램 D로 쇼텐토어 약 25분 → 21:00쯤 다시 트램 D로 숙소',True),
        ]
save('vienna-itinerary.json',I,1)
print('ok')
