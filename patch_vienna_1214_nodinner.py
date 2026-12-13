# 12/14 빈: 플라후타 저녁 취소 → 차노니 후 벨베데레 마켓 → 중앙역 마트 장보기 → 호텔에서 간단히
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]
        assert ks[-4:]==['v-zanoni','v-plachutta','v-xm-belv','v-hotel'],ks[-4:]
        st[-4]['note']='젤라또 한 스쿱 (마너에서 도보 3분)'
        st[-3:]=[
         {"time":"18:35","k":"v-xm-belv","note":"벨베데레 마켓 야경 · 차노니에서 도보 약 10분 → 오페라(Oper) 정류장에서 트램 D로 슐로스 벨베데레 정류장 · 조명 켜진 상궁과 연못 · 마켓 먹거리 조금"},
         {"time":"19:45","k":"v-hbf","note":"중앙역 쇼핑몰(BahnhofCity) 마트 장보기 · 마켓에서 도보 약 10분 · 역 안 마트는 일반 마트보다 늦게까지 영업"},
         {"time":"20:10","k":"v-hotel","note":"숙소에서 간단히 저녁 (도보 5분)"},
        ]
        print([(x['time'],x['k']) for x in st[-6:]])
save('vienna-itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
R=[r for r in R if not (r.get('k')=='v-plachutta' and r.get('d')=='12/14')]
save('reservations.json',R,0)
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-plachutta': p['t']=p['t'].split(' · 12/14')[0]+' (12/14 저녁은 취소)' if '12/14' in p['t'] else p['t']+' (12/14 저녁은 취소)'
    if p['k']=='v-zanoni': p['t']='빈 대표 젤라또 · 12/14 18:00'
save('vienna.json',P,0)
print('ok')
