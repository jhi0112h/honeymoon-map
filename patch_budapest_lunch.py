import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s

G=lambda q:"https://www.google.com/maps/search/?api=1&query="+q.replace(' ','%20')
new=[
 {"k":"b-seoul","n":"서울하우스 (한식)","en":"Seoul House Fő utca 8","c":"food","a":"부다 (세체니 다리 부다 쪽)","lat":47.49951,"lng":19.03991,
  "t":"12/16 점심 · 1990년부터 영업한 부다페스트 첫 한식당 · 고기 구이·비빔밥·떡볶이",
  "tip":"Fő utca 8 · 월~토 11:00~22:00, 일 ~21:00 (지도 데이터) · 가격: 삼겹살 불고기·육회 비빔밥·물냉면 8,900 Ft, 떡볶이 7,900 Ft (2026.11 기준) · 메인·찌개에 밥 무료 · 이번 목록 중 가장 비싼 편 · 예약 seoulhouse.hu/foglalas 또는 +36 1 201 7452",
  "links":[{"t":"구글 지도","u":G("Seoul House Fő utca 8 Budapest")},{"t":"예약","u":"https://seoulhouse.hu/foglalas"}],"w":"Seoul House Fő utca 8"},
 {"k":"b-funkypho","n":"펑키 포 (베트남 쌀국수)","en":"Funky Pho Mozsár utca 7","c":"food","a":"페스트 (오페라극장 옆 골목)","lat":47.50470,"lng":19.06031,
  "t":"12/17 점심 · 언드라시 거리 옆 작은 쌀국수집 · 부다페스트 쌀국수 맛집으로 꼽힘",
  "tip":"Mozsár utca 7 (오페라극장에서 도보 약 3분, 옥토곤역 도보 약 5분) · 월~토 11:30~22:00 (지도 데이터) · 작은 가게라 12시 전후 붐빌 수 있음 · 근처 대안: 당 므어이 퍼 비스트로 (Nagymező utca 51, 저렴, 카드 안 될 수 있음)",
  "links":[{"t":"구글 지도","u":G("Funky Pho Mozsár utca 7 Budapest")}],"w":"Funky Pho Mozsár utca 7"},
 {"k":"b-kbunsik","n":"K-분식 (한식 분식)","en":"K-Bunsik Ráday utca 7","c":"food","a":"페스트 (중앙시장 근처 라다이 거리)","lat":47.48786,"lng":19.06264,
  "t":"12/18 점심 · 양념치킨·떡볶이·비빔밥·김밥 · 중앙시장에서 도보 약 5분",
  "tip":"Ráday utca 7 · 매일 10:00~22:00 · 가격: 순살 양념치킨 5,390 Ft, 후라이드 5,170, 카레 떡볶이 4,480, 비빔밥 4,500, 참치김밥 4,400 (Wolt 기준) · 예약 k-bunsik.eatbu.com · 근처 대안: 고려 비스트로 (Mester utca 46, 치킨 3,590·김밥 2,990, 도보 약 12분)",
  "links":[{"t":"구글 지도","u":G("K-Bunsik Ráday utca 7 Budapest")},{"t":"예약","u":"https://k-bunsik.eatbu.com"}],"w":"K-Bunsik Ráday utca 7"},
 {"k":"b-bamba","n":"밤바 마르하 (버거)","en":"Bamba Marha Deák Ferenc tér 3","c":"food","a":"페스트 (데아크 광장)","lat":47.49703,"lng":19.05389,
  "t":"12/19 점심 · 부다페스트 대표 버거 체인 (2026 Big 7 Travel 세계 버거 50위권) · 앵거스 버거",
  "tip":"Deák Ferenc tér 3 · 매일 11:30~23:00 (지도 데이터) · 버거+감자튀김 약 4,700~5,500 Ft · 피크 시간 대기 있을 수 있음 · 제르보·대성당 마켓에서 도보 약 5분",
  "links":[{"t":"구글 지도","u":G("Bamba Marha Deák Ferenc tér 3 Budapest")}],"w":"Bamba Marha Deák Ferenc tér 3"},
]
for p in new: assert not any(q['k']==p['k'] for q in P)
i=[p['k'] for p in P].index('b-kmart2')+1
P[i:i]=new

def day(d): return [x for x in I if x['d']==d][0]
def rep(d,oldk,newst):
    st=day(d)['stops']; j=[x['k'] for x in st].index(oldk); st[j]=newst

rep('12/16','b-stand25',{"time":"14:00","k":"b-seoul","note":"점심 (한식) · 숙소에서 강변 따라 도보 약 12분 또는 택시 약 5분 · 14:55엔 출발"})
for x in day('12/16')['stops']:
    if x['k']=='b-matthias': x['time']='15:15'; x['note']='마차시 성당 모자이크 지붕 · 서울하우스에서 오르막 도보 약 15분 (또는 택시 약 7분)'
    if x['k']=='b-fisherman': x['time']='15:30'
rep('12/17','b-menza',{"time":"12:00","k":"b-funkypho","note":"점심 (베트남 쌀국수) · 오페라극장에서 도보 약 3분 · 12:55엔 나와서 옥토곤역으로 (도보 약 5분)"})
for x in day('12/17')['stops']:
    if x['k']=='b-opera': x['note']='언드라시 거리 · 오페라극장 외관 (점심 가는 길에)'
rep('12/18','b-forsale',{"time":"12:45","k":"b-kbunsik","note":"점심 (한식 분식: 양념치킨·떡볶이·김밥) · 중앙시장에서 도보 약 5분 · 14:00엔 출발 → 자유의 다리까지 도보 약 10분"})
rep('12/19','b-kollazs',{"time":"12:30","k":"b-bamba","note":"점심 (버거) · 대성당 마켓에서 도보 약 5분 · 13:45엔 출발"})
for x in day('12/19')['stops']:
    if x['k']=='b-hotel' and x['time']=='14:30': x['note']='맡긴 짐 찾기 · 데아크 광장역 M2 → 버차니 광장역 (약 5분) 또는 택시 약 10분'

drop={('12/16','b-stand25'),('12/17','b-menza'),('12/19','b-kollazs')}
n=len(R); R=[r for r in R if not (r['city']=='budapest' and (r['d'],r['k']) in drop)]; assert len(R)==n-3

save('budapest.json',P,0); save('budapest-itinerary.json',I,1); save('reservations.json',R,0)
print('ok')
