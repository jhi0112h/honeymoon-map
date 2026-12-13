# 12/14 빈: 마이슬 운트 샤든 점심 취소 → 12:50 요리(한식) 점심, 15:00 성 페터 성당 무료 오르간 연주에 맞춰 재배치
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-yori' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-meissl'][0]
P.insert(i,{"k":"v-yori","n":"요리 (한식)","en":"Yori Korean Restaurant Wien","c":"food","m":"점심","a":"구시가 (슈투벤토어)","lat":48.2093,"lng":16.3802,
 "t":"12/14 점심 · 비빔밥 등 한식 · 슈테판 대성당에서 도보 약 10분",
 "tip":"Wiesingerstraße 8. 점심 약 11:00~15:30 (월~토, 출처마다 달라 가기 전 확인) · 비빔밥 평 좋음",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Yori+Korean+Restaurant+Wiesingerstra%C3%9Fe+8+Wien"}],
 "w":"Yori Wien"})
for p in P:
    if p['k']=='v-meissl': p['t']='슈니첼 전문 · 슈베르트링 10-12 (12/14 점심 예약은 취소)'
    if p['k']=='v-peterskirche': p['t']='그라벤 옆 바로크 돔 천장 · 매일 15시 무료 오르간 연주 (릴스)'
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]
        a=ks.index('v-albertina'); b=ks.index('v-demel')
        assert ks[a+1:b]==['v-hofburg','v-graben','v-peterskirche','v-stephan','v-leporello','v-meissl'],ks[a+1:b]
        st[a]['note']='미술관 내부 관람 (모네~피카소) 11:30~12:30 · 카를 성당에서 도보 약 13분 · 테라스는 12/13 밤에 다녀옴'
        mid=[
         S('12:50','v-yori','점심 · 한식 (비빔밥 등) · 알베르티나에서 케른트너 거리 따라 도보 약 15분 · 점심 영업 15:30까지'),
         S('13:50','v-stephan','대성당 내부 (30분) · 남탑 전망은 시간 되면'),
         S('14:25','v-leporello','1유로 랜덤 엽서 자판기 (대성당에서 도보 1분, 동전 준비)'),
         S('14:35','v-graben','그라벤 거리·페스트 기념탑'),
         S('14:45','v-peterskirche','15:00 무료 오르간 연주 · 10~15분 일찍 가서 자리 잡기 · 바로크 돔 천장'),
         S('15:35','v-hofburg','콜마르크트 지나 미하엘 광장·왕궁 안뜰 산책 (도보 5분)'),
        ]
        st[a+1:b]=mid
        j=[x['k'] for x in st].index('v-demel'); st[j]['time']='15:50'; st[j]['note']='케이크 디저트 · 제과 공방 구경 (미하엘 광장 바로 옆 콜마르크트)'
        print([(x['time'],x['k']) for x in st])
save('vienna-itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
R=[r for r in R if not (r.get('k')=='v-meissl' and r.get('d')=='12/14')]
save('reservations.json',R,0)
print('ok')
