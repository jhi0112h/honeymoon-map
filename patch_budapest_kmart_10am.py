import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s

assert not any(p['k']=='b-kmart' for p in P)
i=[p['k'] for p in P].index('b-hotel')+1
P.insert(i,{
 "k":"b-kmart","n":"미스터 리 한인마트","en":"Mr. Lee Korean Market","c":"food","a":"페스트 (뉴가티역 근처)",
 "lat":47.51147,"lng":19.06267,
 "t":"저녁거리 장보기 · 컵라면·김치·즉석밥·과자 등 → 숙소에서 저녁",
 "tip":"Podmaniczky utca 51 (뉴가티역에서 도보 약 5분) · 숙소(버차니 광장)에서 트램 4·6번으로 머르기트 다리 건너 뉴가티역 약 15분 · 영업시간·김밥/도시락 등 즉석식품 여부는 확인 못 함 (구글 지도에서 확인) · 숙소 전자레인지·포트 여부 체크",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Mr.%20Lee%20Korean%20Market%20Podmaniczky%20utca%2051%20Budapest"}],
 "w":"Mr. Lee Korean Market"})

def day(d): return [x for x in I if x['d']==d][0]
S=lambda t,k,n,opt=False: dict(time=t,k=k,note=n,**({'opt':True} if opt else {}))
MART='저녁거리 장보기 (약 30분)'

# 12/16
d=day('12/16'); st={x['k']:x for x in d['stops']}
chain=st['b-chain']; chain['note']='왕궁에서 내려와 세체니 다리 건너 페스트 쪽으로 (약 30분)'
d['stops']=[st['b-kelenfold'],d['stops'][1],st['b-stand25'],st['b-matthias'],st['b-fisherman'],st['b-castle'],chain,
 S('18:00','b-kmart',MART+' · 세체니 다리 페스트 쪽에서 트램 2번 → 유거이 마리 광장, 도보 약 10분 (또는 택시 약 10분)'),
 S('18:45','b-batthyany','뉴가티역에서 트램 4·6번으로 머르기트 다리 건너 · 강 건너 국회의사당 야경'),
 S('19:00','b-hotel','체크인 · 한인마트에서 산 음식으로 저녁')]
d['title']='부다페스트 도착 · 부다 성 · 첫 야경 · 한인마트 저녁'

# 12/17
d=day('12/17'); st={x['k']:x for x in d['stops']}
d['stops']=[
 S('10:00','b-hotel','출발 · 버차니 광장역에서 M2 한 정거장 코슈트 광장역'),
 S('10:15','b-parliament',st['b-parliament']['note']),
 S('10:40','b-shoes',st['b-shoes']['note']),
 S('11:05','b-basilica','성당 + 돔 전망대 · 11:45엔 나서기'),
 S('11:50','b-opera',st['b-opera']['note'],True),
 st['b-menza'],st['b-heroes'],st['b-szechenyi'],st['b-icerink'],
 S('17:30','b-kmart',MART+' · 영웅 광장역 M1 → 옥토곤역, 트램 4·6번 → 뉴가티역 (약 20분, 또는 택시 약 15분)'),
 S('18:15','b-hotel','트램 4·6번으로 숙소 · 짐 두고 한인마트 음식으로 저녁 · 19:30 출발'),
 S('19:45','b-xm-basilica','대성당 마켓 · 20:00 정시 외벽 프로젝션 쇼 (시트) · 숙소에서 택시 약 10분'),
 S('21:00','b-hotel','')]
d['stops'][9-1]['note']=d['stops'][9-1]['note'].replace('17:00엔 택시 타고 출발','17:00엔 출발')
d['title']='국회의사당 · 대성당 · 온천 · 대성당 마켓 (10시 시작)'

# 12/18
d=day('12/18'); st={x['k']:x for x in d['stops']}
d['stops']=[
 S('10:00','b-hotel','출발 · 도하니 시나고그까지 택시 약 15분'),
 S('10:20','b-dohany','10시 개장 · 금요일은 14시에 닫아서 오전에',True),
 S('11:30','b-central',st['b-central']['note'].replace('도하니에서','도하니에서')),
 st['b-forsale'],st['b-liberty'],st['b-gellert'],
 S('16:45','b-vorosmarty','마지막 쇼핑 · 마켓과 바치 거리 · 17:40엔 출발'),
 S('18:00','b-kmart',MART+' · 뵈뢰슈머르티 광장에서 택시 약 10분'),
 S('18:45','b-hotel','트램 4·6번으로 숙소 · 한인마트 음식으로 저녁 · 20:05엔 출발'),
 S('20:40','b-cruise',st['b-cruise']['note']+' · 숙소에서 택시 약 10분'),
 S('21:50','b-hotel',st['b-hotel']['note'] if False else '크루즈 21:40쯤 끝 · 택시 약 5분 또는 세체니 다리 건너 도보 약 25분')]
d['stops'][3]['note']='점심 · 중앙시장 바로 맞은편 · 양 많으니 2인 1~2메뉴'
d['title']='도하니 · 중앙 시장 · 겔레르트 언덕 · 쇼핑 · 야경 크루즈 (10시 시작)'

# 12/19
d=day('12/19'); st={x['k']:x for x in d['stops']}
d['stops']=[
 S('10:00','b-hotel','체크아웃 후 짐 맡기기 (체크아웃 12:00) · 제르보까지 택시 약 10분'),
 S('10:20','b-gerbeaud','아침 · 케이크 (분위기 위주, 가격은 높은 편)'),
 S('11:30','b-xm-basilica','낮의 대성당 마켓 · 마지막 기념품',True),
 st['b-kollazs'],[x for x in d['stops'] if x['time']=='14:30'][0],st['b-airport']]

# reservations: drop cancelled dinners & New York café
drop={('12/16','b-deryne'),('12/17','b-getto'),('12/18','b-borkonyha'),('12/18','b-newyork')}
n=len(R); R=[r for r in R if not (r['city']=='budapest' and (r['d'],r['k']) in drop)]; assert len(R)==n-4

for d in I:
    if d['d'] in ('12/16','12/17','12/18','12/19'):
        assert d['stops'][0]['time']>='10:00' or d['d']=='12/16'
save('budapest.json',P,0); save('budapest-itinerary.json',I,1); save('reservations.json',R,0)
print('ok')
