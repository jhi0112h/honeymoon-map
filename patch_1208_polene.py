# 12/8 폴렌느 리슐리외점 추가: 라파예트 → 폴렌느(도보 10분) → 포포라레(도보 5분). 마레 쇼핑 17:35까지로 줄임
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='p-polene' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='p-lafayette'][0]
P.insert(i+1,{"k":"p-polene","n":"폴렌느 리슐리외점","en":"Polène Paris Richelieu","c":"sight","a":"오페라","lat":48.8685,"lng":2.338,
  "t":"12/8 18:25~18:40 · 가방 브랜드 본점 격 매장 · 라파예트에서 도보 약 10분",
  "tip":"69 rue de Richelieu. 매일 10:00~19:30 (공식 사이트). 포포라레까지 도보 약 5분. 다른 파리 매장: 봉 마르셰 백화점 1층(24 rue de Sèvres), 샹젤리제 롱푸앵(2 Rond-Point des Champs-Élysées)",
  "links":[{"t":"공식 매장 안내","u":"https://nl.polene-paris.com/blogs/stores/paris"},{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Pol%C3%A8ne%2069%20rue%20de%20Richelieu%2075002%20Paris"}],
  "w":"Polène Paris"})
for p in P:
    if p['k']=='p-lafayette': p['t']='12/8 18:00~18:15 유리 돔과 크리스마스 트리'
save('paris.json',P,0)

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/8':
        d['title']='베르사유 · 오르세 · 마레 · 라파예트 · 폴렌느 · 샹젤리제 마켓 · 개선문'
        ks=[x['k'] for x in d['stops']]
        i=ks.index('p-marais'); assert ks[i:i+3]==['p-marais','p-lafayette','p-popolare']
        d['stops'][i:i+3]=[
         {"time":"16:05","k":"p-marais","note":"마레 쇼핑 16:05~17:35 · 푸샤르에서 택시 15~20분 또는 지하철 약 20분 · 상점은 화요일 대부분 19~20시까지"},
         {"time":"18:00","k":"p-lafayette","note":"유리 돔과 크리스마스 트리 18:00~18:15 · 마레에서 8호선 생세바스티앵-프루아사르역 → 오페라역 (문 앞에서 문 앞까지 약 25분) · 저녁 시간대라 붐빔"},
         {"time":"18:25","k":"p-polene","note":"폴렌느 리슐리외점 18:25~18:40 (19:30 마감) · 라파예트에서 도보 약 10분"},
         {"time":"18:45","k":"p-popolare","note":"저녁 · 피제리아 포포라레 18:45 예약 완료 · 폴렌느에서 도보 약 5분"}]
save('paris-itinerary.json',I,1)
print('ok')
