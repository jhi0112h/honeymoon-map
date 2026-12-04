import json
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
P=L('paris.json')
if not any(p['k']=='p-pouchard' for p in P):
    i=[j for j,p in enumerate(P) if p['k']=='p-orsay'][0]
    P.insert(i+1,{"k":"p-pouchard","n":"푸샤르 파리","en":"Pouchard Paris","c":"sight","a":"생제르맹",
      "lat":48.8551,"lng":2.3296,"t":"12/8 16:15 · 향수 부티크 (50 rue des Saints-Pères)",
      "tip":"옛 향수를 고증해 되살리는 니치 향수 하우스의 리브 고슈 매장. 화~토 11~19시(일·월 휴무로 알려짐, 방문 전 공식 사이트 확인) · 오르세에서 도보 약 10분",
      "links":[{"t":"공식 사이트","u":"https://www.pouchardparis.com"},{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Pouchard%2050%20rue%20des%20Saints-P%C3%A8res%20Paris"}]})
S('paris.json',P)
I=L('paris-itinerary.json')
for day in I:
    if day['d']=='12/8' and not any(s['k']=='p-pouchard' for s in day['stops']):
        st=day['stops']
        i=[j for j,s in enumerate(st) if s['k']=='p-lafayette'][0]
        st[i]['time']='17:15'; st[i]['note']='쇼핑 17:15~18:30 · 생제르맹에서 메트로 약 20분'
        st.insert(i,{"time":"16:15","k":"p-pouchard","note":"향수 부티크 구경 (16:15~16:50) · 오르세에서 도보 약 10분"})
S('paris-itinerary.json',I,1)
P=L('paris.json')
for p in P:
    if p['k']=='p-lafayette': p['t']='12/8 17:15~18:30 쇼핑'
S('paris.json',P)
