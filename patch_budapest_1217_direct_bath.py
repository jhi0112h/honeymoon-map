import json
f='budapest-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/17'][0]
drop={'b-parliament','b-basilica','b-opera','b-funkypho','b-muvesz'}
st=[x for x in d['stops'] if x['k'] not in drop]
assert st[0]['k']=='b-hotel'
st[0]={'time':'13:05','k':'b-hotel','note':'숙소에서 바로 온천으로 · 버차니 광장역 M2 → 데아크역, M1 갈아타 세체니 퓌르되역 (약 30분)'}
for x in st:
    if x['k']=='b-heroes': x['time']='13:30'; x['note']='세체니 퓌르되역 한 정거장 전 영웅 광장역에서 내려 사진 10분 (선택) · 걸어서 온천까지 약 10분'; x['opt']=True
    if x['k']=='b-szechenyi': x['time']='13:45'
d['stops']=st
d['title']='세체니 온천 · K마트 · 대성당 마켓'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
print([(x['time'],x['k']) for x in st])
