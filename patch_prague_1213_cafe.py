# 12/13 프라하 출발일: 10시 체크아웃·짐 보관 → 카페만 → 짐 찾고 12:36 기차
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
for d in I:
    if d['d']=='12/13':
        d['title']='느긋한 카페 브런치 → 빈'
        d['stops']=[
         S('10:00','hotel','체크아웃 (10:00) 하고 리셉션에 짐 맡기기'),
         S('10:15','ifcafe','브런치 겸 디저트 · 여유 있게 1시간 15분 (숙소에서 도보 약 10분) · 대안: 카페 임페리얼 (도보 약 12분, 아르데코 타일)'),
         S('11:45','hotel','맡긴 짐 찾기 → 중앙역까지 도보 약 10분'),
         S('12:15','hln','12:36 빈행 기차 (예약 완료, 16:19 빈 중앙역 도착) · 플랫폼은 전광판 확인 · 기차 안에서 먹을 샌드위치·음료는 역에서'),
        ]
save('itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r.get('d')=='12/13' and r['k']=='hotel' and r['what'].startswith('체크아웃'): r['time']='10:00'
save('reservations.json',R,0)
print('ok')
