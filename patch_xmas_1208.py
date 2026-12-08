# 12/7에 못 간 샹젤리제·튈르리 크리스마스 마켓을 12/8(베르사유 날) 저녁 포포라레 다음으로 옮김
#  샹젤리제 마켓 화요일 22시 종료 → 먼저, 튈르리 마켓 23:30 전후 종료(paris.fr 23:45) → 나중
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/7':
        d['title']='루브르 · 오랑주리 · 바토무슈'
        assert [x['k'] for x in d['stops'][-3:]]==['p-champs','p-tuileries','p-hyatt']
        d['stops']=d['stops'][:-3]+[{"time":"21:00","k":"p-hyatt","note":"호텔 이동 · 선착장에서 택시 약 15분 (크리스마스 마켓은 12/8 저녁으로 옮김)"}]
    if d['d']=='12/8':
        d['title']='베르사유 · 오르세 · 라파예트 · 크리스마스 마켓'
        assert d['stops'][-1]['k']=='p-hyatt' and d['stops'][-2]['k']=='p-popolare'
        d['stops']=d['stops'][:-1]+[
         {"time":"20:00","k":"p-champs","note":"샹젤리제 크리스마스 마켓 (화요일 22시 종료라 먼저) · 포포라레에서 택시 약 15분 · 콩코르드 광장 쪽으로 걸으며 구경"},
         {"time":"21:15","k":"p-tuileries","note":"콩코르드 광장 건너 튈르리 마켓 (23:30쯤까지) · 뱅쇼·관람차"},
         {"time":"22:15","k":"p-hyatt","note":"호텔 이동 · 지하철 1호선 튈르리역 → 포르트 마요역 약 15분 (갈아타기 없음), 또는 택시 약 15분"}]
save('paris-itinerary.json',I,1)

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='p-tuileries':
        p['t']='12/8 21:15~22:15 · 2026.11.14~2027.1.3'
        p['tip']='튈르리 정원 리볼리 거리 쪽. 매일 11시~23:30쯤 (paris.fr은 23:45). 입장 무료, 놀이기구는 유료'
    if p['k']=='p-champs':
        p['t']='12/8 20:00~21:15 · 10년 만에 다시 열리는 마켓 · 2026.11.22~2027.1.4'
save('paris.json',P,0)
print('ok')
