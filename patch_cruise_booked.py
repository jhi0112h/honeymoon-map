# 12/18 도나우 크루즈 예약 완료 반영: 마이리얼트립 Legenda 고급, 페스트 7번 선착장, 20:40 출발
# 사용: python3 patch_cruise_booked.py [state.json put.json]  (공유 코드는 TRIP_CODE 환경 변수)
import json, os, sys
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

CRUISE='도나우 강 야경 크루즈 20:40 예약 완료 (마이리얼트립 · Legenda 고급, 음료 1잔) · 페스트 7번 선착장(인터컨티넨탈~메리어트 호텔 사이) · 20:25까지 도착 · 바우처는 마이리얼트립 채팅'
def fix(stops):
    for s in stops:
        if s['k']=='b-borkonyha' and s.get('time')=='18:00':
            s['note']='허니문 디너 · 미쉐린 와인 키친 (예약 완료) · 20:10쯤 나와 선착장까지 도보 약 12분'
        elif s['k']=='b-cruise':
            s['time']='20:40'; s['note']=CRUISE
        elif s['k']=='b-hotel' and s.get('time')=='21:45':
            s['time']='21:50'; s['note']='크루즈 21:40쯤 끝 · 택시 약 5분 또는 세체니 다리 건너 도보 약 25분'
    assert any(s['k']=='b-cruise' and s['time']=='20:40' for s in stops)
    return stops

I=L('budapest-itinerary.json')
for d in I:
    if d['d']=='12/18': fix(d['stops'])
S('budapest-itinerary.json',I,1)

P=L('budapest.json')
for p in P:
    if p['k']=='b-cruise':
        p['t']='Legenda 고급 야경 크루즈 1시간 (예약 완료)'
        p['tip']='페스트 7번 선착장(인터컨티넨탈~메리어트 사이) · 15분 전 도착 · 실내 선실에서 보다가 사진은 갑판에서'
S('budapest.json',P)

R=L('reservations.json')
for r in R:
    if r['k']=='b-cruise' and r['d']=='12/18':  # what 은 공유 DB 예약 체크 키라 바꾸지 않음
        r['time']='20:40'; r['note']='예약 완료 · 마이리얼트립 Legenda 고급, 페스트 7번 선착장 20:40'
S('reservations.json',R)

if len(sys.argv)>2:
    st=json.load(open(sys.argv[1]))
    pe=json.loads(next(r['value'] for r in st if r['key']=='planEdit:budapest'))
    fix(pe['12/18'])
    open(sys.argv[2],'w').write(json.dumps({"p_code":os.environ.get('TRIP_CODE',''),"p_key":"planEdit:budapest","p_value":json.dumps(pe,ensure_ascii=False)},ensure_ascii=False))
print('ok')
