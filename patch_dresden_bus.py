# 12/11 드레스덴 당일치기 플릭스버스를 실제 표에 맞춤 (이름·생년월일·예약번호는 공개 사이트라 넣지 않음)
#  갈 때: 10:45 프라하 중앙역(공사로 2026/8/3부터 오플레탈로바 거리 정류장) → 12:55 드레스덴 중앙역(바이리셰 거리, 5~7번) · 좌석 1A·1B
#  올 때: 19:50 드레스덴 중앙역(국제선 1~2번) → 21:40 프라하 플로렌츠 버스터미널 · 좌석 1C·1D
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

# 프라하 장소: 플로렌츠 추가, 중앙역 카드에 버스 정류장 안내
s,P=load('places.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='florenc' for p in P)
P.append({"k":"florenc","n":"플로렌츠 버스터미널","en":"Praha ÚAN Florenc","c":"hotel","a":"신시가 북동쪽","lat":50.0897,"lng":14.4398,
 "t":"12/11 21:40 드레스덴발 플릭스버스 도착",
 "tip":"숙소까지 도보 약 15분, 또는 지하철 C선 플로렌츠역 → 흘라브니 나드라지역 한 정거장 · 밤이라 피곤하면 볼트 택시",
 "w":"Florenc bus station"})
for p in P:
    if p['k']=='hln':
        p['t']='12/9 공항버스(AE) 도착 · 12/11 10:45 드레스덴행 플릭스버스 · 12/13 12:36 빈행 기차 출발'
        p['tip']+=' · 플릭스버스 정류장은 공사로 역 서쪽 오플레탈로바 거리(Opletalova)로 옮겨짐 (2026/8/3부터)'
save('places.json',P,0)

s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']!='12/11': continue
    st=d['stops']; assert [x['k'] for x in st]==['hotel','bredov','hotel']
    st[0]['note']='출발 · 버스가 2시간이라 커피·빵 테이크아웃 · 중앙역 앞 버스 정류장까지 도보 약 10분'
    st.insert(1,{"time":"10:30","k":"hln","note":"10:45 드레스덴행 플릭스버스 (좌석 1A·1B, 12:55 도착) · 정류장은 공사로 역 서쪽 오플레탈로바 거리 · 15분 전 도착 · 드레스덴 탭에 이어짐"})
    st[2]={"time":"21:40","k":"florenc","note":"드레스덴발 플릭스버스 도착 · 숙소 쪽으로 도보 약 15분 또는 지하철 C선 한 정거장"}
    st.insert(3,{"time":"22:00","k":"bredov","note":"출출하면 숙소 옆 늦은 식사 (선택, 마감 시간 확인)","opt":True})
    st[4]['time']='22:45'
save('itinerary.json',I,1)

# 드레스덴
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    st=d['stops']; assert st[0]['k']=='dd-bus' and st[-1]['k']=='dd-bus'
    st[0]['note']='플릭스버스 도착 (10:45 프라하 출발) · 바이리셰 거리 정류장 5~7번'
    st[-1]['note']='19:50 프라하행 플릭스버스 (좌석 1C·1D) · 국제선은 바이리셰 거리 정류장 1~2번 · 15분 전 도착 · 21:40 프라하 플로렌츠 도착'
save('dresden-itinerary.json',I,1)

s,P=load('dresden.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='dd-bus':
        p['t']='도착 12:55 (정류장 5~7번) · 복귀 플릭스버스 19:50 (국제선 정류장 1~2번)'
        p['tip']='중앙역 남쪽 바이리셰 거리(Bayrische Straße 12) 정류장. 국제선(프라하행)은 1~2번, 그 밖의 노선은 5~7번. 15분 전 도착, 전날 플릭스버스 앱에서 위치 확인'
save('dresden.json',P,0)

# 예약 목록 (what·k 는 체크 키라 유지)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r['what']=='프라하 ↔ 드레스덴 플릭스버스':
        r['note']='예약 완료 · 갈 때 10:45 프라하 중앙역(오플레탈로바 거리) → 12:55 드레스덴 · 올 때 19:50 드레스덴(국제선 1~2번) → 21:40 프라하 플로렌츠'
save('reservations.json',R,0)
print('ok')
