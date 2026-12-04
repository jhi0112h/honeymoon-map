# 날짜별 첫 장소를 호텔 출발로 맞춤 (도착일 공항·역 출발은 제외): 빈 12/14, 부다페스트 12/17·12/18
import json, sys
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

ADD={
 ('vienna','12/14'):{"time":"08:40","k":"v-hotel","note":"출발 · 벨베데레 상궁까지 도보 약 15분 (9시 오픈)"},
 ('budapest','12/17'):{"time":"08:20","k":"b-hotel","note":"출발 · 투어 15분 전(8:45) 도착 · 버차니 광장역(도보 5분)에서 M2 한 정거장 코슈트 광장역, 또는 택시 약 10분"},
 ('budapest','12/18'):{"time":"08:10","k":"b-hotel","note":"출발 · 뉴욕 카페까지 택시 약 15분, 또는 버차니 광장역에서 M2로 블라하 루저 광장역 (약 20분)"},
}
def fix(city,day,stops):
    h=ADD[(city,day)]
    act=[s for s in stops if not s.get('off')]
    if act and act[0]['k']==h['k']: return stops
    for s in stops:
        if s['k']=='b-newyork': s['note']=s['note'].replace(' · 숙소에서 택시 약 15분','')
    return [dict(h)]+stops

FILES={'vienna':'vienna-itinerary.json','budapest':'budapest-itinerary.json'}
for city,f in FILES.items():
    I=L(f)
    for d in I:
        if (city,d['d']) in ADD: d['stops']=fix(city,d['d'],d['stops'])
    S(f,I,1)

# 공유 DB 편집본(put_state 요청 JSON)에도 같은 처리
if len(sys.argv)>1:
    req=json.load(open(sys.argv[1])); pe=json.loads(req['p_value'])
    city=req['p_key'].split(':')[1]
    for day in list(pe):
        if (city,day) in ADD: pe[day]=fix(city,day,pe[day])
    req['p_value']=json.dumps(pe,ensure_ascii=False)
    open(sys.argv[1],'w').write(json.dumps(req,ensure_ascii=False))
