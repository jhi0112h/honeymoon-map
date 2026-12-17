import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
assert not any(p['k']=='b-andrassy' for p in P)
i=[p['k'] for p in P].index('b-vaci')+1
P.insert(i,{"k":"b-andrassy","n":"언드라시 거리 (명품 거리)","en":"Andrássy út Budapest","c":"sight","a":"페스트 (데아크 광장 ~ 오페라극장)","lat":47.5010,"lng":19.0560,
 "t":"유네스코 세계유산 가로수 대로 · 데아크 광장~오페라극장 구간에 명품 부티크 · 차분하고 고급스러운 분위기",
 "tip":"데아크 광장(바이치-질린스키 거리 쪽)에서 시작해 오페라극장까지 도보 약 10~15분 · 지하로 M1(세계에서 두 번째로 오래된 지하철)이 같은 길을 따라 달림 · 오페라 앞 뮈베스 카페·칼라스 카페",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Andr%C3%A1ssy%20%C3%BAt%20Budapest"}],"w":"Andrássy út Budapest"})
d=[x for x in I if x['d']=='12/18'][0]; st={x['k']:x for x in d['stops']}
S=lambda t,k,n,opt=False: dict(time=t,k=k,note=n,**({'opt':True} if opt else {}))
mid=[
 S('13:15','b-parisi','화려한 유리 돔 아케이드 구경 (K-분식에서 도보 약 12분) · 13:45엔 바치 거리로'),
 S('13:50','b-vaci','바치 거리 북쪽 구간만 짧게 · 향수: 더글라스 (11/a)와 뮐러 (16) 가격 비교 · 헝가리는 부가세 27%라 비싸면 12/19 공항 면세점과 비교 · 14:30엔 데아크 광장으로'),
 S('14:35','b-andrassy','데아크 광장에서 오페라극장까지 명품 거리 걸으며 구경 (약 20분)'),
 S('15:00','b-muvesz','예쁜 클래식 카페에서 커피·케이크 · 오페라극장 맞은편 · 칼라스 카페(오페라 바로 옆)도 대안 · 15:40엔 오페라역으로'),
 S('15:55','b-vorosmarty','오페라역 M1 → 뵈뢰슈머르티 광장역 (약 5분) · 해 질 무렵(15:55) 조명 켜진 크리스마스 마켓 · 16:40엔 출발'),
]
hotel17=[x for x in d['stops'] if x['k']=='b-hotel' and x['time']=='17:00'][0]
hotel17['time']='17:00'
d['stops']=[st['b-hotel'] if False else d['stops'][0], st['b-dohany'], st['b-kbunsik']]+mid+[hotel17, st['b-borkonyha'], st['b-cruise'], d['stops'][-1]]
d['title']='도하니 · 파리지 우드바르 · 향수 쇼핑 · 언드라시 거리·카페 · 야경 크루즈 (10시 시작)'
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print([(x['time'],x['k']) for x in d['stops']])
