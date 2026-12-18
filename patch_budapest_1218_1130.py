import json
f='budapest-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/18'][0]
st=[x for x in d['stops'] if x['k']!='b-dohany']
st[0]={'time':'11:30','k':'b-hotel','note':'출발 · 버차니 광장역 M2 → 데아크역 (약 10분) + 도보 약 7분'}
for x in st:
    if x['k']=='b-mcd': x['time']='11:55'; x['note']='점심 · 12:50엔 파리지 우드바르로 (도보 약 5분)'
d['stops']=st
d['title']='파리지 우드바르 · 향수 쇼핑 · 언드라시 거리·카페 · 뵈뢰슈머르티 마켓 · 야경 크루즈'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
print([(x['time'],x['k']) for x in st])
