# 12/8 순서 변경: 푸샤르 → 마레 → 라파예트 트리 → 포포라레 (라파예트에서 저녁까지 도보 15분)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/8':
        d['title']='베르사유 · 오르세 · 마레 · 라파예트 · 샹젤리제 마켓 · 개선문'
        ks=[x['k'] for x in d['stops']]
        i=ks.index('p-lafayette'); assert ks[i:i+3]==['p-lafayette','p-marais','p-popolare']
        d['stops'][i:i+3]=[
         {"time":"16:05","k":"p-marais","note":"마레 쇼핑 16:05~17:50 · 푸샤르에서 택시 15~20분 또는 지하철 약 20분 · 상점은 화요일 대부분 19~20시까지"},
         {"time":"18:15","k":"p-lafayette","note":"유리 돔과 크리스마스 트리 18:15~18:30 · 마레에서 8호선 생세바스티앵-프루아사르역 → 오페라역 (문 앞에서 문 앞까지 약 25분) · 저녁 시간대라 붐빔"},
         {"time":"18:45","k":"p-popolare","note":"저녁 · 피제리아 포포라레 18:45 예약 완료 · 라파예트에서 도보 약 15분"}]
save('paris-itinerary.json',I,1)

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='p-lafayette': p['t']='12/8 18:15~18:30 유리 돔과 크리스마스 트리'
save('paris.json',P,0)
print('ok')
