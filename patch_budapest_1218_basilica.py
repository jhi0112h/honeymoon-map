import json
f='budapest-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
d=[x for x in I if x['d']=='12/18'][0]; st=d['stops']
for x in st:
    if x['k']=='b-hotel' and x['time']=='17:15':
        x['note']='숙소 복귀 (뵈뢰슈머르티역 M1 → 데아크역 M2 → 버차니 광장, 약 15분) · 쇼핑백 두고 휴식 · 저녁: 피자 배달 (Wolt·foodora 앱, 17:30쯤 주문) · 19:10 출발 → 대성당까지 택시 약 10분'
    if x['k']=='b-cruise': x['note']=x['note'].replace(' · 숙소에서 택시 약 10분',' · 대성당에서 도보 약 12분')
j=[x['k'] for x in st].index('b-cruise')
st.insert(j,{'time':'19:25','k':'b-xm-basilica','note':'대성당 크리스마스 마켓 (어제 못 본 곳) · 20:00 정시 외벽 프로젝션 쇼 보고 바로 출발 · 20:10엔 선착장으로 (도보 약 12분, 20:25까지 도착)'})
d['title']='파리지 우드바르 · 향수 쇼핑 · 언드라시 거리·카페 · 뵈뢰슈머르티·대성당 마켓 · 야경 크루즈'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
print([(x['time'],x['k']) for x in st])
