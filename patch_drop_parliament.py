# 12/17 국회의사당 실내 투어 취소 (공식 매진, 재판매가 비쌈) → 외관만 보고 강변의 신발로. 아침 출발 여유 있게.
import json
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

I=L('budapest-itinerary.json')
for d in I:
    if d['d']!='12/17': continue
    st=d['stops']
    h=next(s for s in st if s['k']=='b-hotel' and s.get('time')=='08:20')
    h['time']='09:30'; h['note']='출발 · 버차니 광장역(도보 5분)에서 M2 한 정거장 코슈트 광장역, 또는 강변 따라 머르기트 다리 건너 도보 약 30분'
    p=next(s for s in st if s['k']=='b-parliament')
    p['time']='09:45'; p['note']='외관 사진 · 코슈트 광장에서 정면, 강변 쪽으로 돌아 도나우 강 쪽 파사드 (실내 투어는 매진으로 안 감)'
    shoes=next(s for s in st if s['k']=='b-shoes')
    shoes['time']='10:15'
S('budapest-itinerary.json',I,1)

R=L('reservations.json')
n=len(R); R=[r for r in R if not (r['k']=='b-parliament' and r['d']=='12/17')]
assert len(R)==n-1
S('reservations.json',R)
print('ok')

# 장소 카드: 실내 투어 → 외관
P=L('budapest.json')
for p in P:
    if p['k']=='b-parliament':
        p['t']='외관 · 코슈트 광장 정면과 강변 파사드 (실내 투어는 공식 매진이라 안 감)'
        p['tip']='건너편 버차니 광장에서 보는 야경이 더 유명 · 실내는 당일 08:00 방문자 센터 현장표가 소량 있음'
S('budapest.json',P)
