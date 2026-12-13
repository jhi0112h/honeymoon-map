# 12/13 빈: 국립도서관 대회당 제외, 안스 키친 저녁 먼저 → 바로 옆 카를 성당 야경·아트 어드벤트 마켓 → 오페라부터 야경 코스
# 12/14: 카를 성당은 오늘 밤 봤으니 제외, 벨베데레 여유 있게
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n: dict(time=t,k=k,note=n)
for d in I:
    if d['d']=='12/13':
        st=d['stops']; ks=[x['k'] for x in st]
        assert ks==['v-hbf','v-hotel','v-prunksaal','v-opera','v-albterrace','v-burggarten','v-ans','v-heldenplatz','v-xm-mtp','v-rathaus','v-hotel'],ks
        d['title']='빈 도착 · 카를 성당 · 릴스 야경 코스 · 시청 광장 마켓'
        d['stops']=[st[0],st[1],
         S('17:30','v-ans','저녁 먼저 · 베트남 음식 (숙소에서 U1 카를스플라츠 2정거장) · 일요일 21시 마감'),
         S('18:30','v-karlskirche','식당 바로 옆 · 조명 켜진 카를 성당 + 성당 앞 아트 어드벤트 마켓'),
         S('19:05','v-opera','카를 성당에서 도보 약 7분 · 조명 켜진 오페라극장 (릴스 코스 시작)'),
         S('19:15','v-albterrace','오페라극장 바로 뒤 · 에스컬레이터로 올라가 오페라극장 전경'),
         S('19:30','v-burggarten','모차르트 동상'),
         S('19:45','v-heldenplatz','신왕궁 야경'),
         S('20:00','v-xm-mtp','링 도로 건너 박물관 사이 마켓'),
         S('20:30','v-rathaus','시청 광장 크리스마스 마켓 · 하트 나무 포토존'),
         S('21:30','v-hotel','트램 D로 숙소 복귀'),
        ]
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]
        assert ks[1:4]==['v-belvedere','v-karlskirche','v-khm'],ks[:4]
        del st[2]
        st[1]['note']="오픈 입장 · 클림트 '키스' · 11:10까지 여유 있게 (카를 성당은 12/13 밤에 다녀옴)"
        st[2]['note']=st[2]['note'].replace('카를 성당에서 도보 약 15분','벨베데레에서 트램 D로 약 15분 (부르크링 하차)')
save('vienna-itinerary.json',I,1)
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-ans': p['t']='12/13 저녁 17:30 · 베트남 음식 · 카를 성당 바로 옆'
    if p['k']=='v-prunksaal' and '12/13' in p['t']: p['t']=p['t']+' (12/13 일정에서 제외)'
save('vienna.json',P,0)
print('ok')
