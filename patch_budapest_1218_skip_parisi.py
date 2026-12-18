import json
f='budapest-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/18'][0]
st=[x for x in d['stops'] if x['k']!='b-parisi']
T={'b-mcd':('11:55','점심 · 12:40엔 바치 거리로 (바로 옆 골목)'),
   'b-vaci':('12:45',None),'b-neroli':('13:30',None),'b-andrassy':('14:00',None),
   'b-muvesz':('14:20',None),'b-vorosmarty':('15:30',None)}
for x in st:
    if x['k'] in T:
        x['time']=T[x['k']][0]
        if T[x['k']][1]: x['note']=T[x['k']][1]
    if x['k']=='b-vaci': x['note']=x['note'].replace('14:30엔 데아크 광장으로','13:25엔 네롤리로')
    if x['k']=='b-neroli': x['note']=x['note'].replace('15:00엔','14:00엔')
    if x['k']=='b-muvesz': x['note']=x['note'].replace('16:00엔 오페라역으로','15:15엔 오페라역으로')
    if x['k']=='b-vorosmarty': x['note']='오페라역 M1 → 뵈뢰슈머르티 광장역 (약 5분) · 해 질 무렵(15:55) 조명 켜지는 크리스마스 마켓 · 16:30엔 출발'
    if x['k']=='b-hotel' and x['time']=='17:15': x['time']='16:45'
d['stops']=st
d['title']='바치 거리 향수 쇼핑 · 언드라시 거리·카페 · 뵈뢰슈머르티·대성당 마켓 · 야경 크루즈'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
for x in st: print(x['time'],x['k'],x['note'][:90])
