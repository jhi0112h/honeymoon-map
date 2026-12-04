# 12/16 빈 → 부다페스트 기차를 실제 표에 맞춤: RJ 1031, 빈 중앙역 10:27 → 부다페스트 켈렌푈드역 12:58 (켈레티역 아님), 4호차 3·4번
# (표 번호·QR 은 공개 사이트라 넣지 않음)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
TRAIN='RJ 1031 · 4호차 3·4번'

# 부다페스트 장소: 켈레티역 → 켈렌푈드역
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
i=next(i for i,p in enumerate(P) if p['k']=='b-keleti')
P[i]={"k":"b-kelenfold","n":"부다페스트 켈렌푈드역","en":"Budapest-Kelenföld railway station","c":"hotel","a":"부다 남서쪽","lat":47.4644,"lng":19.0198,
 "t":f"12/16 12:58 빈발 기차 도착 ({TRAIN}, 10:27 출발)",
 "tip":"켈레티역이 아니라 켈렌푈드역에서 내림 (부다 쪽, 종점 전 역) · 숙소까지 택시(볼트 앱) 약 15~20분 · 지하철 M4 역과 연결",
 "w":"Budapest-Kelenföld railway station"}
save('budapest.json',P,0)

s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/16':
        st=d['stops']; assert st[0]['k']=='b-keleti' and st[1]['k']=='b-hotel'
        st[0]={"time":"12:58","k":"b-kelenfold","note":f"빈발 기차 도착 ({TRAIN}, 10:27 출발) · 켈레티역 아님, 켈렌푈드역에서 내리기"}
        st[1]['time']='13:30'; st[1]['note']='켈렌푈드역에서 택시(볼트 앱) 약 15~20분 · 짐 맡기기 (체크인은 오후)'
save('budapest-itinerary.json',I,1)

# 빈
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/16':
        st=d['stops']; assert st[0]['k']=='v-hotel' and st[1]['k']=='v-hbf'
        st[0]['time']='09:45'; st[0]['note']='체크아웃 (11:00 마감) → 중앙역 도보 약 5분'
        st[1]['time']='10:05'; st[1]['note']=f'10:27 부다페스트행 기차 ({TRAIN}, 2시간 31분) · 12:58 켈렌푈드역 도착 · 부다페스트 탭에 이어짐'
save('vienna-itinerary.json',I,1)

s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-hbf':
        p['t']=f'12/13 16:19 프라하발 기차 도착 · 12/16 10:27 부다페스트행 출발 ({TRAIN})'
        p['tip']='숙소까지 도보 약 5~10분. 12/16 기차는 부다페스트 켈렌푈드역(12:58) 도착'
save('vienna.json',P,0)

# 예약 목록 (what·k 는 체크 키라 유지)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r['k']=='v-hbf' and r['d']=='12/16':
        r['time']='10:27'; r['note']=f'예약 완료 · {TRAIN} · 빈 중앙역 10:27 → 부다페스트 켈렌푈드역 12:58'
save('reservations.json',R,0)
print('ok')
