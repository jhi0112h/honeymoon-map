# 12/14 빈: 알베르티나 → 미술사 박물관 (11:30 시간 지정 티켓 예약 완료) + 돔 카페
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-khm' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-albertina'][0]
P.insert(i,{"k":"v-khm","n":"미술사 박물관 (돔 카페)","en":"Kunsthistorisches Museum Wien","c":"sight","a":"마리아 테레지엔 광장","lat":48.2037,"lng":16.3617,
 "t":"12/14 11:30 시간 지정 티켓 (예약 완료) · 브뤼헐·페르메이르 · 돔 아래 카페",
 "tip":"매일 10~18시 (목 21시) · 2026.9부터 시간 지정 티켓만 입장 · 성인 온라인 €22 · 2층 브뤼헐 방(바벨탑·눈 속의 사냥꾼), 페르메이르 '회화의 기술' · 쿠펠할레 카페 10:00~17:30 (주방 16:30까지), 입장권 필요",
 "links":[{"t":"공식 사이트","u":"https://khm.at/en/visit"},{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Kunsthistorisches+Museum+Wien"}],
 "w":"Kunsthistorisches Museum"})
for p in P:
    if p['k']=='v-albertina': p['t']='모네~피카소 상설전 (12/14 내부 관람은 미술사 박물관으로 변경, 테라스만 12/13 밤)'
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]; a=ks.index('v-albertina')
        st[a]={"time":"11:30","k":"v-khm","note":"11:30 시간 지정 티켓 (예약 완료) · 브뤼헐 방·페르메이르 → 돔 아래 카페에서 커피 · 12:40엔 나서기 · 카를 성당에서 도보 약 15분"}
        T={'v-yori':('13:05','점심 · 한식 (비빔밥 등) · 박물관 앞 폴크스테아터역 U3 → 슈테판플라츠, 도보 포함 약 20분 · 점심 영업 15:30까지'),
           'v-stephan':('14:05','대성당 내부 (25분) · 남탑 전망은 시간 되면'),
           'v-leporello':('14:30',None),'v-graben':('14:40',None),
           'v-peterskirche':('14:50','15:00 무료 오르간 연주 · 10분 일찍 가서 자리 잡기 · 바로크 돔 천장')}
        for x in st:
            if x['k'] in T and not (x['k']=='v-graben' and x['time']=='17:30'):
                x['time']=T[x['k']][0]
                if T[x['k']][1]: x['note']=T[x['k']][1]
        print([(x['time'],x['k']) for x in st])
save('vienna-itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
j=[n for n,r in enumerate(R) if r.get('k')=='v-belvedere'][0]
R.insert(j+1,{"city":"vienna","d":"12/14","time":"11:30","k":"v-khm","what":"미술사 박물관 시간 지정 티켓","st":"done","note":"11:30 예약 완료 (사용자 확인 2026-12-13) · 돔 카페는 입장권으로 이용"})
save('reservations.json',R,0)
print('ok')
