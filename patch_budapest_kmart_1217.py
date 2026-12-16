import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s

assert not any(p['k']=='b-kmart2' for p in P)
i=[p['k'] for p in P].index('b-kmart')+1
P.insert(i,{
 "k":"b-kmart2","n":"K마트 (K-mart)","en":"K-mart Honvéd utca 38","c":"food","a":"페스트 (국회의사당 북동쪽)",
 "lat":47.51148,"lng":19.05032,
 "t":"12/17 저녁거리 장보기 · 아시아·한국 식료품 → 숙소에서 저녁",
 "tip":"Honvéd utca 38 (5구) · 월~토 10:30~19:30, 일요일 휴무 (오픈스트리트맵 기준, 구글 지도에서 확인) · 코슈트 광장역(M2)에서 도보 약 8분 → M2 한 정거장이면 버차니 광장(숙소)",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=K-mart%20Honv%C3%A9d%20utca%2038%20Budapest"}],
 "w":"K-mart Honvéd utca 38"})

d=[x for x in I if x['d']=='12/17'][0]
for st in d['stops']:
    if st['k']=='b-kmart':
        st['k']='b-kmart2'
        st['note']='저녁거리 장보기 (약 30분, 19:30 마감) · 시민공원에서 택시 약 15분 (또는 M1 → 바이치-질린스키역, M3 → 뉴가티역, 도보 약 10분)'
    elif st['time']=='18:15' and st['k']=='b-hotel':
        st['note']='코슈트 광장역까지 도보 약 8분 → M2 한 정거장 버차니 광장 · 짐 두고 K마트 음식으로 저녁 · 19:30 출발'
assert any(st['k']=='b-kmart2' for st in d['stops'])
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print('ok')
