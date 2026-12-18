import json
f='budapest-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/18'][0]
st=[x for x in d['stops'] if x['k']!='b-borkonyha']
for x in st:
    if x['k']=='b-hotel' and x['time']=='17:15':
        x['note']='숙소 복귀 (뵈뢰슈머르티역 M1 → 데아크역 M2 → 버차니 광장, 약 15분) · 쇼핑백 두고 휴식 · 저녁: 피자 배달 (Wolt·foodora 앱, 18시쯤 주문) · 20:05 출발 → 선착장까지 택시 약 10분'
    if x['k']=='b-cruise': x['note']=x['note']+' · 숙소에서 택시 약 10분'
d['stops']=st
d['title']='파리지 우드바르 · 향수 쇼핑 · 언드라시 거리·카페 · 뵈뢰슈머르티 마켓 · 숙소 피자 · 야경 크루즈'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
print([(x['time'],x['k']) for x in st])
