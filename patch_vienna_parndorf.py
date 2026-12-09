# 빈: 12/15 프라이라움 이후 판도르프 아웃렛 폐장(21시)까지 (아웃렛 안 카페 자허)
#      국립도서관 대회당은 12/13(일, 18시 마감) 도착 직후로 이동, 벨베데레 마켓(선택)은 빠짐
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-parndorf' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-freiraum'][0]
P.insert(i+1,{"k":"v-parndorf","n":"판도르프 디자이너 아웃렛","en":"Designer Outlet Parndorf","c":"sight","a":"근교 (부르겐란트)","lat":47.9714,"lng":16.8706,
  "t":"12/15 14:10~21:00 (폐장까지) · 빈 중앙역에서 기차 약 35분 · 안에 카페 자허",
  "tip":"평일 09:00~21:00, 토 ~18:00, 일요일 휴무 (출처마다 마감 20~21시로 달라 공식 사이트 확인). 가는 법: 빈 중앙역 → 파른도르프 오르트역 기차 약 35분 → B10 버스나 택시 5~10분. 우버·택시면 빈까지 약 40분. 아웃렛 한가운데 카페 자허 파빌리온(원조 자허토르테) + 자허 매장(토르테 3가지 크기 포장). 비EU 거주자는 택스 리펀드 서류 챙기기",
  "links":[{"t":"공식 (McArthurGlen)","u":"https://www.mcarthurglen.com/en/outlets/at/designer-outlet-parndorf/plan-your-visit/"},
           {"t":"카페 자허 판도르프","u":"https://www.sacher.com/en/restaurants/cafe-sacher-parndorf/"},
           {"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Designer%20Outlet%20Parndorf"}],
  "w":"Designer Outlet Parndorf"})
for p in P:
    if p['k']=='v-prunksaal':
        p['t']="바로크 도서관 '프룽크잘' · 12/13(일) 17:00~17:45"
        p['tip']='겨울(10~5월) 월요일 휴관, 금~일 09:00~18:00 → 12/13 도착일 18시 마감 전에. 숙소에서 트램 D로 오페라 근처까지 약 10분 + 요제프 광장까지 도보 5분'
    if p['k']=='v-sacher':
        p['t']='원조 자허토르테 (시트) · 12/15는 판도르프 아웃렛 안 카페 자허로'
        p['tip']='12/15 판도르프 아웃렛 안에 카페 자허 파빌리온이 있어 거기서 먹기로 변경. 빈 본점은 온라인 예약 불가, 예약 없이 줄서기 (오후 30~40분) · 포장 전용 매장(케른트너 거리)은 줄이 짧음'
    if p['k']=='v-salm': p['t']='자가양조 맥주 + 립 · 벨베데레 옆 (Rennweg 8) · 이번 일정에서는 빠짐'
    if p['k']=='v-xm-belv': p['t']='2026.11.20~12.13 · 상궁 앞 · 이번 일정에서는 빠짐 (12/13은 국립도서관)'
save('vienna.json',P,0)

s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/13':
        d['title']='빈 도착 · 국립도서관 · 릴스 야경 코스 · 시청 광장 마켓'
        st=d['stops']; ks=[x['k'] for x in st]
        assert ks[:8]==['v-hbf','v-hotel','v-xm-belv','v-opera','v-albterrace','v-burggarten','v-heldenplatz','v-xm-mtp']
        T={'v-opera':'17:55','v-albterrace':'18:10','v-burggarten':'18:30','v-heldenplatz':'18:45','v-xm-mtp':'19:00','v-rathaus':'19:30'}
        new=[st[0],st[1],{"time":"17:00","k":"v-prunksaal","note":"국립도서관 대회당 17:00~17:45 (일요일 18시 마감) · 숙소 앞에서 트램 D로 약 10분 + 요제프 광장까지 도보 5분"}]
        for x in st[3:]:
            if x['k'] in T: x['time']=T[x['k']]
            if x['k']=='v-opera': x['note']='국립도서관에서 도보 5분 · 조명 켜진 오페라극장 (릴스 코스 시작)'
            new.append(x)
        d['stops']=new
    if d['d']=='12/15':
        d['title']='쇤브룬 궁전 · 판도르프 아웃렛 (카페 자허)'
        st=d['stops']; ks=[x['k'] for x in st]
        i=ks.index('v-freiraum'); assert ks[:i+1]==['v-hotel','v-schoenbrunn','v-xm-schoen','v-gloriette','v-freiraum']
        st[i]['note']='곰인형 크리스마스 포토스팟 12:30~12:50 (지하철 U4→U6 베스트반호프역, 도보 5분)'
        d['stops']=st[:i+1]+[
         {"time":"14:10","k":"v-parndorf","note":"폐장(21:00)까지 쇼핑 · 12:50 베스트반호프에서 18번 트램으로 중앙역(약 15분) → 13:20쯤 기차로 파른도르프 오르트역(약 35분) → B10 버스나 택시 5~10분 · 16:30쯤 아웃렛 안 카페 자허에서 자허토르테 (카페 마감이 20~21시라 늦지 않게) · 점심·저녁은 아웃렛 안에서 · 자허 매장에서 토르테 포장도 가능"},
         {"time":"21:45","k":"v-hotel","note":"폐장 후 우버·택시로 숙소 약 40분 (짐 많을 때 편함), 또는 버스·택시로 파른도르프 오르트역 → 기차로 중앙역(약 35분, 늦은 시간 배차 확인) → 숙소 도보 5분"}]
save('vienna-itinerary.json',I,1)

s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
n=len(R); R=[r for r in R if r['k']!='v-salm']; assert len(R)==n-1
save('reservations.json',R,0)
print('ok')
