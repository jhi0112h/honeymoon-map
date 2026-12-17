import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
G=lambda q:"https://www.google.com/maps/search/?api=1&query="+q.replace(' ','%20')
new=[
 {"k":"b-muvesz","n":"뮈베스 카페 (Művész Kávéház)","en":"Művész Kávéház Andrássy út 29","c":"cafe","a":"페스트 (오페라극장 맞은편)","lat":47.50255,"lng":19.05905,
  "t":"1898년 문을 연 언드라시 거리의 클래식 카페 · 오페라극장 맞은편 · 케이크와 커피",
  "tip":"Andrássy út 29 · 매일 9:00~20:00 (가이드 기준, 확인 필요) · 오랜 휴업 후 다시 문을 열었다는 기사 있음 · 펑키 포에서 도보 약 3분 · 대안: 칼라스 카페 (오페라극장 바로 옆, 아르데코 인테리어, 화~토 12시 개점, 월 휴무)",
  "links":[{"t":"공식","u":"https://muveszkavehaz.com"},{"t":"구글 지도","u":G("Művész Kávéház Andrássy út 29 Budapest")}],"w":"Művész Kávéház Andrássy út 29"},
 {"k":"b-callas","n":"칼라스 카페 (Callas)","en":"Callas Cafe Andrássy út 20","c":"cafe","a":"페스트 (오페라극장 바로 옆)","lat":47.50225,"lng":19.05830,
  "t":"오페라극장 옆 아르데코 카페 · 시그니처 케이크·쇼믈로이 갈루슈커 · 뮈베스 카페 대안",
  "tip":"Andrássy út 20 · 화~토 12:00~24:00, 일 12:00~23:00, 월 휴무 (가이드 기준, 확인 필요) · 전화 +36 1 354 0954",
  "links":[{"t":"공식","u":"https://callascafe.hu/cafe-in-budapest.html"},{"t":"구글 지도","u":G("Callas Cafe Andrássy út 20 Budapest")}],"w":"Callas Cafe Andrássy út 20"},
]
for p in new: assert not any(q['k']==p['k'] for q in P)
i=[p['k'] for p in P].index('b-funkypho')+1
P[i:i]=new

d=[x for x in I if x['d']=='12/17'][0]; st=d['stops']
for x in st:
    if x['k']=='b-basilica': x['note']='성당 내부 + 돔 전망대 (실내·엘리베이터) · 11:40엔 나서기 → 언드라시 거리 명품·브랜드 매장 구경하며 오페라 쪽으로'
    if x['k']=='b-opera': x['note']='언드라시 거리 · 오페라극장 외관 (점심 가는 길에)'
    if x['k']=='b-funkypho': x['note']='점심 (베트남 쌀국수) · 오페라극장에서 도보 약 3분 · 12:40엔 나서기'
    if x['k']=='b-heroes': x['time']='13:25'; x['note']='오페라역에서 지하철 M1 약 8분 · 영웅 광장 사진 10분'
    if x['k']=='b-szechenyi':
        x['time']='13:40'; x['note']=x['note'].replace('온천 약 3시간 20분','온천 약 3시간')
j=[x['k'] for x in st].index('b-funkypho')+1
st.insert(j,{"time":"12:45","k":"b-muvesz","note":"예쁜 클래식 카페에서 커피·케이크 (약 30분) · 펑키 포에서 도보 약 3분 · 칼라스 카페(오페라 바로 옆)도 대안 · 13:15엔 오페라역으로"})
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print([(x['time'],x['k']) for x in st])
