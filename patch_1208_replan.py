# 12/8 재구성: 베르사유 11:30까지 → 12:30 오르세 근처 점심(라 본 엑스퀴즈) → 오르세 14:00~15:00 (1시간)
#  → 푸샤르 → 라파예트 트리 → 마레 쇼핑 → 포포라레 (이후 그대로)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
GM='https://www.google.com/maps/search/?api=1&query='

s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k'] in ('p-bonneexcuse','p-assanabel') for p in P)
i=[j for j,p in enumerate(P) if p['k']=='p-campana'][0]
P[i:i]=[
 {"k":"p-bonneexcuse","n":"라 본 엑스퀴즈","en":"La Bonne Excuse","c":"food","m":"점심","a":"중심가","lat":48.8585,"lng":2.3285,
  "t":"12/8 12:30 점심 · 프렌치 비스트로 · 평점 4.7 (리뷰 약 790개) · 오르세에서 도보 약 5분",
  "tip":"48 rue de Verneuil. 작은 식당이라 오전에 전화 예약 추천 (+33 1 42 61 50 21) · 일·월 휴무로 알려져 있어 화요일 점심 OK (영업시간 공식 확인 못 함) · 대안 (근처): 아사나벨 · 레 장티케르",
  "links":[{"t":"Gault&Millau","u":"https://fr.gaultmillau.com/fr/restaurant/la-bonne-excuse"},{"t":"구글 지도","u":GM+"La%20Bonne%20Excuse%2048%20rue%20de%20Verneuil%2075007%20Paris"}],
  "w":"La Bonne Excuse"},
 {"k":"p-assanabel","n":"아사나벨 생제르맹","en":"Assanabel Saint-Germain","c":"food","a":"중심가","lat":48.8556,"lng":2.3343,
  "t":"12/8 점심 라 본 엑스퀴즈 대안 · 레바논 음식 · 평점 4.8 · 오르세에서 도보 약 10분",
  "tip":"38 rue Jacob. 점심 12:00~14:30 · 메제·그릴, 비프 부르기뇽도 평이 좋음 · 오픈테이블 예약 가능",
  "links":[{"t":"오픈테이블","u":"https://opentable.ca/r/restaurant-assanabel-saint-germain-des-pres-cuisine-libanaise-paris"},{"t":"구글 지도","u":GM+"Assanabel%2038%20rue%20Jacob%2075006%20Paris"}],
  "w":"Assanabel Saint-Germain"}]
for p in P:
    if p['k']=='p-campana':
        p['tip']='미술관 입장권 필요. 관람 중 커피·디저트로 쉬어 가기 · 12/8 점심은 오르세 밖 라 본 엑스퀴즈로 변경'
        p['t']='오르세 5층 대형 시계 옆 카페 · 12/8 관람 중 쉬어 가기 (선택)'
    if p['k']=='p-versailles': p['t']='12/8 10:00~11:30 · RER C · 티켓 예약 완료'
    if p['k']=='p-lafayette': p['t']='12/8 16:00~16:25 유리 돔과 크리스마스 트리'
save('paris.json',P,0)

s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/8':
        d['title']='베르사유 · 오르세 · 라파예트 · 마레 · 샹젤리제 마켓 · 개선문'
        ks=[x['k'] for x in d['stops']]
        assert ks[:7]==['p-hyatt','p-versailles','p-orsay','p-campana','p-pouchard','p-lafayette','p-popolare']
        d['stops']=[d['stops'][0],
         {"time":"10:00","k":"p-versailles","note":"10:00~11:30 (티켓 예약 완료) · 11:30에 나와서 역까지 도보 10분"},
         {"time":"12:30","k":"p-bonneexcuse","note":"점심 12:30~13:45 · RER C 베르사유 샤토 리브 고슈역 11:45쯤 → 뮈제 도르세역 약 40분, 역에서 도보 5분 · 오전에 전화 예약 추천 · 대안 (근처): 아사나벨 · 레 장티케르"},
         {"time":"14:00","k":"p-orsay","note":"관람 14:00~15:00 (1시간, 예약 시간 맞춰) · 쉬고 싶으면 5층 카페 캄파나"},
         {"time":"15:10","k":"p-pouchard","note":"향수 부티크 구경 15:10~15:40 · 오르세에서 도보 약 10분"},
         {"time":"16:00","k":"p-lafayette","note":"유리 돔과 크리스마스 트리 16:00~16:25 · 생제르맹에서 지하철 약 20분"},
         {"time":"16:50","k":"p-marais","note":"마레 쇼핑 16:50~18:30 · 오페라역 8호선 → 생세바스티앵-프루아사르역 (문 앞에서 문 앞까지 약 25분) · 상점은 화요일 대부분 19~20시까지"},
         {"time":"18:45","k":"p-popolare","note":"저녁 · 피제리아 포포라레 18:45 예약 완료 · 마레에서 도보 약 15분"}]+d['stops'][7:]
save('paris-itinerary.json',I,1)
print('ok')
