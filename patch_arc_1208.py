# 12/8 샹젤리제 마켓 끝나고 개선문 야경 (밖에서 보기, 입장 없음) → 1호선 한 정거장으로 호텔
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='p-arc' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='p-champs'][0]
P.insert(i+1,{"k":"p-arc","n":"개선문","en":"Arc de Triomphe","c":"night","a":"샹젤리제","lat":48.8738,"lng":2.2950,
  "t":"12/8 22:15 야경 · 밖에서 보기 (입장 없음)",
  "tip":"샹젤리제 거리 끝. 조명 켜진 개선문과 크리스마스 조명 거리를 함께 보기. 광장 원형 차도는 절대 건너지 말고 샹젤리제 거리 보도에서 사진 (개선문 아래로 가는 지하도는 밤늦게 닫혀 있을 수 있음). 전망대는 겨울 22:30까지(마지막 입장 약 21:45), 엘리베이터 공사로 계단 284개",
  "w":"Arc de Triomphe"})
save('paris.json',P,0)

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/8':
        d['title']='베르사유 · 오르세 · 라파예트 · 샹젤리제 마켓 · 개선문'
        assert [x['k'] for x in d['stops'][-2:]]==['p-champs','p-hyatt']
        d['stops']=d['stops'][:-1]+[
         {"time":"22:15","k":"p-arc","note":"개선문 야경 · 마켓 끝(롱푸앵)에서 샹젤리제 거리 따라 도보 약 15분, 또는 1호선 프랭클린 D. 루스벨트역 → 샤를 드 골-에투알역 2정거장 · 사진 찍고 마무리"},
         {"time":"22:40","k":"p-hyatt","note":"호텔 이동 · 지하철 1호선 샤를 드 골-에투알역 → 포르트 마요역 한 정거장 (약 3분), 또는 택시 약 5분"}]
save('paris-itinerary.json',I,1)
print('ok')
