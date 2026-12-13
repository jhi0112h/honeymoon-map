# 12/13 빈: 알베르티나 테라스·부르크가르텐을 저녁 전에 (오페라 바로 옆) → 안스 키친 → 영웅 광장부터 이어서
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n: dict(time=t,k=k,note=n)
for d in I:
    if d['d']=='12/13':
        st=d['stops']; ks=[x['k'] for x in st]; a=ks.index('v-opera')
        assert ks[a:]==['v-opera','v-ans','v-albterrace','v-burggarten','v-heldenplatz','v-xm-mtp','v-rathaus','v-hotel']
        st[a:]=[
         S('17:55','v-opera','국립도서관에서 도보 5분 · 조명 켜진 오페라극장 (릴스 코스 시작)'),
         S('18:05','v-albterrace','오페라극장 바로 뒤 · 에스컬레이터로 올라가 오페라극장 전경'),
         S('18:20','v-burggarten','모차르트 동상 (테라스에서 바로 옆)'),
         S('18:45','v-ans','저녁 · 베트남 음식 (부르크가르텐에서 도보 약 12분) · 일요일 21시 마감'),
         S('20:00','v-heldenplatz','식당에서 도보 약 15분 · 신왕궁 야경'),
         S('20:15','v-xm-mtp','링 도로 건너 박물관 사이 마켓'),
         S('20:45','v-rathaus','시청 광장 크리스마스 마켓 · 하트 나무 포토존'),
         S('21:45','v-hotel','트램 D로 숙소 복귀'),
        ]
save('vienna-itinerary.json',I,1)
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-ans': p['t']='12/13 저녁 18:45 · 베트남 음식 · 오페라극장·부르크가르텐에서 도보 약 10분'
save('vienna.json',P,0)
print('ok')
