# 두 번째 일정 점검 반영 (12/4)
# - 12/6 저녁: 더 스테이크하우스 19:45 예약 완료 (식당가로 잘못 바뀌었던 것 되돌림)
# - 12/10 로칼 들로우하 18:15 예약 완료 · 원본 12/10 을 공유 편집본(실제 계획)과 같게
# - 12/11 겐제디프 예약 못 함 → 예약 없이, 대안 안내
# - 12/12 숙소 출발 08:50 (로레타 10시 종 연주 여유)
# - 12/7 튈르리 마켓 → 호텔 이동 수단
# 사용: python3 patch_review2_fixes.py [state.json put_paris.json put_prague.json]  (공유 코드는 TRIP_CODE 환경 변수)
import json, os, sys
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

STEAK={"time":"19:45","k":"p-steakhouse","note":"저녁 · 더 스테이크하우스 19:45 예약 완료 (디즈니 빌리지) · 21:00 성 야간 쇼 전에 나오기"}
def fix6(stops):
    for i,s in enumerate(stops):
        if s.get('time')=='19:45' and s['k'] in ('p-dvillage','p-steakhouse'): stops[i]=dict(STEAK)
    assert any(s['k']=='p-steakhouse' for s in stops); return stops
LOKAL='맥주펍 · 탱크 필스너 + 가벼운 안주 (18:15 예약 완료)'
def fix10(stops):
    for s in stops:
        if s['k']=='lokal': s['time']='18:15'; s['note']=LOKAL
    return stops

# 파리
I=L('paris-itinerary.json')
for d in I:
    if d['d']=='12/6': fix6(d['stops'])
    if d['d']=='12/7':
        for s in d['stops']:
            if s['k']=='p-hyatt' and s.get('time')=='22:00':
                s['note']='호텔 이동 · 지하철 1호선 튈르리역 → 포르트 마요역 약 15분 (갈아타기 없음), 또는 택시 약 15분'
S('paris-itinerary.json',I,1)

D=L('disney.json')
for t in D['timeline']:
    if t['t']=='19:45':
        t.update({'park':'디즈니 빌리지','what':'저녁 · 더 스테이크하우스 (예약 완료)','note':'19:45 예약 · 21:00 성 야간 쇼 전에 나오기 · 파크 입구까지 도보 약 5분'})
for f in D['food']:
    if f['n'].startswith('더 스테이크하우스'):
        f['tip']='19:45 예약 완료. 대안(예약 문제 생기면): 브라세리 로잘리(500석), 로열 펍'
def dump_disney(D):
    J=lambda v: json.dumps(v,ensure_ascii=False,separators=(',',':'))
    out=['{']; items=list(D.items())
    for i,(k,v) in enumerate(items):
        end=',' if i<len(items)-1 else ''
        if isinstance(v,list):
            out.append(f'{J(k)}:['); out+=[' '+J(e)+(',' if j<len(v)-1 else '') for j,e in enumerate(v)]; out.append(']'+end)
        else: out.append(f'{J(k)}:{J(v)}{end}')
    return '\n'.join(out+['}'])+'\n'
_o=open('disney.json',encoding='utf-8').read(); assert dump_disney(json.loads(_o))==_o
open('disney.json','w',encoding='utf-8').write(dump_disney(D))

# 프라하 (12/10 원본은 공유 편집본으로 맞춤)
st=json.load(open(sys.argv[1])) if len(sys.argv)>1 else None
I=L('itinerary.json')
for d in I:
    if d['d']=='12/10' and st:
        d['stops']=json.loads(next(r['value'] for r in st if r['key']=='planEdit:prague'))['12/10']
    if d['d']=='12/10': fix10(d['stops'])
    if d['d']=='12/12':
        h=d['stops'][0]; assert h['k']=='hotel' and h['time']=='09:00'; h['time']='08:50'
S('itinerary.json',I,1)

# 드레스덴
I=L('dresden-itinerary.json')
for d in I:
    for s in d['stops']:
        if s['k']=='dd-gaense':
            s['note']='점심 · 작센 전통 요리 · 예약 못 함 → 예약 없이 (금요일 점심은 저녁보다 한산) · 줄 길면 대안 (근처): 드레스덴 1900 · 쿠처셴케 · 안나 임 슐로스'
S('dresden-itinerary.json',I,1)

# 예약 목록 (what 은 공유 DB 체크 키: '로칼 들로우하 저녁' 은 이미 체크돼 있음)
R=L('reservations.json')
for r in R:
    if r['k']=='lokal' and r['d']=='12/10':
        r.update({'time':'18:15','what':'로칼 들로우하 저녁','note':'18:15 예약 완료'})
    if r['k']=='p-steakhouse' and r['d']=='12/6':
        r.update({'time':'19:45','note':'19:45 예약 완료 (디즈니랜드 파리 앱)'})
S('reservations.json',R)

# 공유 편집본 put 요청
if len(sys.argv)>3:
    code=os.environ.get('TRIP_CODE','')
    pe=json.loads(next(r['value'] for r in st if r['key']=='planEdit:paris')); fix6(pe['12/6'])
    open(sys.argv[2],'w').write(json.dumps({"p_code":code,"p_key":"planEdit:paris","p_value":json.dumps(pe,ensure_ascii=False)},ensure_ascii=False))
    pe=json.loads(next(r['value'] for r in st if r['key']=='planEdit:prague')); fix10(pe['12/10'])
    open(sys.argv[3],'w').write(json.dumps({"p_code":code,"p_key":"planEdit:prague","p_value":json.dumps(pe,ensure_ascii=False)},ensure_ascii=False))
print('ok')
