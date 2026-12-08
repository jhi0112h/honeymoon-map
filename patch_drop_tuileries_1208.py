# 12/8 저녁 튈르리 마켓 빼고 샹젤리제 마켓만 (22시 종료까지)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/8':
        assert [x['k'] for x in d['stops'][-3:]]==['p-champs','p-tuileries','p-hyatt']
        d['stops']=d['stops'][:-3]+[
         {"time":"20:00","k":"p-champs","note":"샹젤리제 크리스마스 마켓 20:00~22:00 (화요일 22시 종료) · 포포라레에서 택시 약 15분, 콩코르드 광장 쪽에서 내려 롱푸앵(원형 교차로) 방향으로 걸으며 구경"},
         {"time":"22:00","k":"p-hyatt","note":"호텔 이동 · 지하철 1호선 프랭클린 D. 루스벨트역 → 포르트 마요역 약 10분 (갈아타기 없음), 또는 택시 약 10분"}]
save('paris-itinerary.json',I,1)

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='p-tuileries': p['t']='2026.11.14~2027.1.3 · 이번 일정에서는 빠짐'
    if p['k']=='p-champs': p['t']='12/8 20:00~22:00 · 10년 만에 다시 열리는 마켓 · 오두막 약 200개 · 2026.11.22~2027.1.4'
save('paris.json',P,0)
print('ok')
