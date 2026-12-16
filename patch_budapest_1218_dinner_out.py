import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/18'][0]
st=d['stops']
ks=[x['k'] for x in st]
i=ks.index('b-kmart'); assert st[i+1]['k']=='b-hotel'
st[i:i+2]=[{"time":"18:00","k":"b-borkonyha","note":"저녁 (밖에서) · 보르코냐 예약을 안 취소했으면 그대로 · 취소했으면 선착장 근처 대안: 콜라주 브라세리 (그레샴 팰리스, 선착장 도보 약 5분) · 스푼 더 보트 (선착장 바로 옆 선상 레스토랑) · 20:10쯤 나와 선착장까지 도보 약 12분"}]
for x in st:
    if x['k']=='b-vorosmarty': x['note']='마지막 쇼핑 · 마켓과 바치 거리'
    if x['k']=='b-cruise': x['note']=x['note'].replace(' · 숙소에서 택시 약 10분','')
d['title']='도하니 · 중앙 시장 · 겔레르트 언덕 · 쇼핑 · 저녁 외식 · 야경 크루즈 (10시 시작)'
save('budapest-itinerary.json',I,1)
print('ok')
