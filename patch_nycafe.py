# 12/18 부다페스트: 뉴욕 카페를 8:30 아침(예약 없이, 대기 짧은 시간)으로 옮기고 동선 재정렬
import json
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

def new_morning(stops):
    by={s['k']:s for s in stops}
    head=[
      {"time":"08:30","k":"b-newyork","note":"아침 (8:30~9:45) · 예약 없이 선착순, 7~9시가 대기 가장 짧음 · 숙소에서 택시 약 15분 · 음식은 비싸고 평범하다는 평이라 커피·디저트 위주로"},
      {"time":"10:00","k":"b-dohany","note":"10시 개장 · 금요일은 14시에 닫아서 오전에 · 뉴욕 카페에서 도보 약 12분","opt":True},
      {"time":"11:15","k":"b-central","note":"파프리카 기념품 · 2층 랑고시는 간식으로 맛만 · 도하니에서 도보 약 17분 또는 트램"},
    ]
    fs=dict(by['b-forsale']); fs['note']=fs['note'].replace('점심 · 양 많으니 2인 1~2메뉴','점심 · 중앙시장 바로 맞은편 · 양 많으니 2인 1~2메뉴')
    rest=[s for s in stops if s['k'] not in ('b-central','b-dohany','b-newyork','b-forsale')]
    return head+[fs]+rest

I=L('budapest-itinerary.json')
for d in I:
    if d['d']=='12/18' and d['stops'][0]['k']!='b-newyork':
        d['stops']=new_morning(d['stops'])
        for s in d['stops']:
            if s['k']=='b-borkonyha': s['time']='18:00'   # 공유 편집본(예약 시간)과 맞춤
S('budapest-itinerary.json',I,1)

P=L('budapest.json')
for p in P:
    if p['k']=='b-newyork':
        p['t']='12/18 08:30 아침 · 세상에서 가장 아름다운 카페'
        p['tip']=('7~18시는 예약 없이 선착순. 대기는 7~9시·22시 이후 가장 짧고 9~14시가 가장 김(붐비면 30~60분). '
                  '예약은 공식 사이트 온라인만 가능하고 12/18(금)은 예약 자리 없음(12/4 확인). 가격대 높음')
S('budapest.json',P)

# 공유 DB 편집본(planEdit:budapest)에 같은 변경을 적용한 값을 출력 → put_state 로 반영
import sys
if len(sys.argv)>1:
    st=json.load(open(sys.argv[1]))
    pe=json.loads(next(r['value'] for r in st if r['key']=='planEdit:budapest'))
    if pe['12/18'][0]['k']!='b-newyork': pe['12/18']=new_morning(pe['12/18'])
    import os  # 공유 코드는 저장소에 남기지 않고 실행 시 TRIP_CODE 환경 변수로 받음
    open(sys.argv[2],'w').write(json.dumps({"p_code":os.environ.get('TRIP_CODE',''),"p_key":"planEdit:budapest","p_value":json.dumps(pe,ensure_ascii=False)},ensure_ascii=False))
