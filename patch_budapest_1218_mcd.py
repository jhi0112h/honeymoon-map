import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
assert not any(p['k']=='b-mcd' for p in P)
i=[p['k'] for p in P].index('b-parisi')
P.insert(i,{"k":"b-mcd","n":"맥도날드 (레기 포슈타 거리)","en":"McDonald's Régi posta utca 10","c":"food","a":"페스트 (바치 거리 옆)","lat":47.49450,"lng":19.05184,
 "t":"12/18 점심 · 바치 거리 바로 옆 맥도날드 · 파리지 우드바르까지 도보 약 5분",
 "tip":"Régi posta utca 10 · 매일 07:00~24:00 (지도 데이터) · 키오스크 영어 주문 가능 · 근처 다른 지점: 뮤제움 쾨루트 1/b (아스토리아역 쪽)",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=McDonald%27s%20R%C3%A9gi%20posta%20utca%2010%20Budapest"}],"w":"McDonald's Régi posta utca 10"})
d=[x for x in I if x['d']=='12/18'][0]
for j,x in enumerate(d['stops']):
    if x['k']=='b-dohany': x['note']='10시 개장 · 금요일은 14시에 닫아서 오전에 · 11:55엔 나서기'
    if x['k']=='b-kbunsik':
        d['stops'][j]={"time":"12:15","k":"b-mcd","note":"점심 · 도하니에서 아스토리아역 M2 → 데아크역 한 정거장 + 도보, 또는 도보 약 15분"}
    if x['k']=='b-parisi': x['time']='13:00'; x['note']='화려한 유리 돔 아케이드 구경 (맥도날드에서 도보 약 5분) · 13:45엔 바치 거리로'
assert any(x['k']=='b-mcd' for x in d['stops'])
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print([(x['time'],x['k']) for x in d['stops']])
