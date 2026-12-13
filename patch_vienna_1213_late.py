# 12/13 빈: 저녁 19:30~20:00 종료 기준 재조정, 시청 광장 마켓 먼저(마감 전), 22:40 숙소
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
for d in I:
    if d['d']=='12/13':
        st=d['stops']; assert st[2]['k']=='v-ans'
        d['stops']=[st[0],st[1],
         S('18:45','v-ans','저녁 (19:30~20:00 식사 끝)'),
         S('20:00','v-karlskirche','식당 바로 옆 · 조명 켜진 카를 성당·연못 반영 + 아트 어드벤트 마켓 (마켓은 닫는 중일 수 있음)'),
         S('20:25','v-opera','카를 성당에서 도보 약 7분 · 조명 켜진 오페라극장'),
         S('20:35','v-albterrace','오페라극장 바로 뒤 · 에스컬레이터로 올라가 오페라극장 전경'),
         S('20:55','v-rathaus','마켓 닫기 전에 먼저 · 오페라 정류장에서 트램 D·1·71로 라트하우스플라츠/부르크테아터 약 5분 (도보 15분) · 하트 나무 포토존'),
         S('21:45','v-heldenplatz','시청에서 폴크스가르텐 지나 도보 약 10분 · 신왕궁 야경'),
         S('21:55','v-burggarten','모차르트 동상 (공원 문 닫혔으면 링 도로에서 외관만)',True),
         S('22:05','v-xm-mtp','박물관 사이 광장 조명 (마켓은 닫혔을 수 있음)'),
         S('22:15','v-hotel','부르크링 정류장에서 트램 D로 중앙역 방향 약 20분 → 22:40쯤 숙소'),
        ]
save('vienna-itinerary.json',I,1)
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-ans': p['t']='12/13 저녁 · 베트남 음식 · 카를 성당 바로 옆'
save('vienna.json',P,0)
print('ok')
