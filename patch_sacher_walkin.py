# 12/15 카페 자허: 온라인 예약 불가 확인 (12/4, 공식 예약 시스템 · 12/24 전까지 빈자리 없음) → 예약 없이, 대안 안내
import json
def L(f): return json.load(open(f,encoding='utf-8'))

f='vienna-itinerary.json'; s=open(f,encoding='utf-8').read(); I=json.loads(s)
assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    for x in d['stops']:
        if x['k']=='v-sacher' and d['d']=='12/15':
            x['note']='원조 자허토르테 (시트) · 온라인 예약 불가(12/4 확인) → 예약 없이 줄서기, 오후라 30~40분 예상 · 줄 길면 케른트너 거리 자허 매장에서 포장 또는 뒤편 카페 모차르트'
open(f,'w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')

f='vienna.json'; s=open(f,encoding='utf-8').read(); P=json.loads(s)
assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-sacher':
        p['tip']='온라인 예약 불가(12월 중순은 만석) · 예약 없이 줄서기, 오후 30~40분 · 포장 전용 매장(케른트너 거리)은 줄이 짧음 · 대안: 카페 모차르트(바로 뒤편)'
open(f,'w',encoding='utf-8').write(json.dumps(P,ensure_ascii=False,indent=0)+'\n')
print('ok')
