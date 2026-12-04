# 프라하 탭에 도시 간 이동 추가: 12/9 파리발 공항 도착 → AE 버스 → 중앙역 → 숙소, 12/13 숙소 → 중앙역 12:36 빈행 기차
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)

s,P=load('places.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
NEW=[
 {"k":"prg","n":"바츨라프 하벨 공항","en":"Václav Havel Airport Prague","c":"hotel","a":"공항","lat":50.1008,"lng":14.2600,
  "t":"12/9 17:05 파리발 도착 (15:20 출발)",
  "tip":"시내는 AE 버스(공항 익스프레스)로 중앙역까지 약 35분, 표는 버스에서 카드로 결제 · 짐이 많거나 늦으면 공항 공식 택시 승강장 또는 볼트 앱 (시내까지 약 30분)",
  "w":"Václav Havel Airport Prague"},
 {"k":"hln","n":"프라하 중앙역","en":"Praha hlavní nádraží","c":"hotel","a":"신시가","lat":50.0831,"lng":14.4353,
  "t":"12/9 공항버스(AE) 도착 · 12/13 12:36 빈행 기차 출발",
  "tip":"숙소에서 도보 약 10분 · 출발 플랫폼은 15~20분 전에 전광판에 뜸 · 역 안 빵집·편의점에서 기차 점심 사기 좋음",
  "w":"Praha hlavní nádraží"},
]
have={p['k'] for p in P}
for n in NEW:
    assert n['k'] not in have
    P.append(n)
open('places.json','w',encoding='utf-8').write(json.dumps(P,ensure_ascii=False,indent=0)+'\n')

s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    st=d['stops']
    if d['d']=='12/9':
        assert st[0]['k']=='hotel' and st[0]['time']=='19:00'
        st[0]['note']='중앙역에서 도보 약 10분 · 체크인'
        st[0:0]=[
         {"time":"17:05","k":"prg","note":"파리발 도착 (15:20 출발) · 짐 찾고 AE 버스(공항 익스프레스)로 중앙역, 약 35분 · 표는 버스에서 카드 결제 · 늦거나 힘들면 택시(볼트 앱) 약 30분"},
         {"time":"18:35","k":"hln","note":"AE 버스 종점 · 숙소까지 도보 약 10분"},
        ]
    if d['d']=='12/13':
        h=st[-1]; assert h['k']=='hotel' and h['time']=='11:40'
        h['note']='맡긴 짐 찾기 → 중앙역까지 도보 약 10분'
        st.append({"time":"12:15","k":"hln","note":"12:36 빈행 기차 (예약 완료, 16:19 빈 중앙역 도착) · 플랫폼은 전광판 확인 · 점심은 역에서 샌드위치·빵·음료 사서 기차 안에서"})
open('itinerary.json','w',encoding='utf-8').write(json.dumps(I,ensure_ascii=False,indent=1)+'\n')
print('ok')
