import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
assert not any(p['k']=='b-neroli' for p in P)
i=[p['k'] for p in P].index('b-andrassy')
P.insert(i,{"k":"b-neroli","n":"네롤리 럭셔리 퍼퓨머리 (메종 프란시스 커정)","en":"NEROLI Parfüméria Andrássy út 2","c":"sight","a":"페스트 (언드라시 거리 시작점)","lat":47.50023,"lng":19.05551,
 "t":"니치 향수 전문점 · 메종 프란시스 커정 취급 (바카라 루쥬 540 시향·구매 가능) · 언드라시 거리 2번지",
 "tip":"Andrássy út 2 · 전화 +36 1 264 2640 · 사이트 기준 바카라 루쥬 540 EDP 70ml 96,800 Ft, 엑스트레 70ml 136,800 Ft (재고·가격은 매장 확인) · 다른 지점: Régiposta utca 19 (맥도날드 근처) · 영업시간 확인 못 함 · 택스 리펀드 서류 요청",
 "links":[{"t":"바카라 루쥬 540 (네롤리)","u":"https://neroli.hu/en/products/baccarat-rouge-540"},{"t":"네롤리 공식","u":"https://neroli.hu/en"},{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=NEROLI%20Parf%C3%BCm%C3%A9ria%20Andr%C3%A1ssy%20%C3%BAt%202%20Budapest"}],"w":"NEROLI Parfüméria Andrássy út 2"})
d=[x for x in I if x['d']=='12/18'][0]; st=d['stops']
j=[x['k'] for x in st].index('b-andrassy')
st.insert(j,{"time":"14:35","k":"b-neroli","note":"메종 프란시스 커정 시향·구매 (언드라시 거리 시작점, 데아크 광장에서 도보 약 3분) · 바카라 루쥬 540 등 · 15:00엔 언드라시 거리 걷기 시작"})
for x in st:
    if x['k']=='b-andrassy': x['time']='15:00'; x['note']='오페라극장까지 명품 거리 걸으며 구경 (약 20분)'
    if x['k']=='b-muvesz': x['time']='15:20'; x['note']=x['note'].replace('15:40엔 오페라역으로','16:00엔 오페라역으로')
    if x['k']=='b-vorosmarty': x['time']='16:15'; x['note']=x['note'].replace('해 질 무렵(15:55) 조명 켜진','조명 켜진').replace('16:40엔 출발','16:55엔 출발')
    if x['k']=='b-hotel' and x['time']=='17:00': x['time']='17:15'; x['note']=x['note'].replace('17:40 출발','17:40 출발')
    if x['k']=='b-vaci': x['note']=x['note']+' · 메종 프란시스 커정은 네롤리(다음 일정)에서'
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print([(x['time'],x['k']) for x in st])
