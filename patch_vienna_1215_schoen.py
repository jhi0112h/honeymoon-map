import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s

day=[d for d in I if d['d']=='12/15'][0]
new={
 'v-schoenbrunn':('09:15','그랜드 투어 · 입장 09:15~09:30 시간대 (예매 완료)'),
 'v-xm-schoen':('10:45','궁전 앞 크리스마스 마켓 (시트)'),
 'v-gloriette':('11:15','정원 언덕 오르기 · 카페에서 커피와 전망 · 12:00쯤 출발'),
 'v-freiraum':('12:40','곰인형 크리스마스 포토스팟 12:40~13:00 (쇤브룬역 U4 → 렝가세 U6 → 베스트반호프역, 도보 5분)'),
}
for st in day['stops']:
    k=st['k']
    if k in new: st['time'],st['note']=new[k]
    elif k=='v-hotel' and st['time']=='08:15':
        st['time']='08:30'
        st['note']='출발 · 지하철로 쇤브룬역 약 30분 + 역에서 궁전 입구 도보 약 10분 (입장 09:15~09:30)'
    elif k=='v-parndorf':
        o=st['note']
        st['note']=o.replace('12:50 베스트반호프에서','13:00 베스트반호프에서').replace('13:20쯤 기차로','13:30쯤 기차로')
        assert st['note']!=o
        st['time']='14:20'

for r in R:
    if r.get('d')=='12/15' and r['k']=='v-schoenbrunn':
        r['time']='09:15'; r['st']='done'; r['note']='입장 09:15~09:30 시간대'

save('vienna-itinerary.json',I,1); save('reservations.json',R,0)
print('ok')
