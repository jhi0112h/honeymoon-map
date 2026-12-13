# 12/13 빈 첫날 저녁: 포 84 → 안스 키친 카를스플라츠 (일요일 21시 마감이라 야경 코스 중간 18:05 저녁)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-ans' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-pho84'][0]
P.insert(i,{"k":"v-ans","n":"안스 키친 카를스플라츠 (베트남)","en":"An's Kitchen Karlsplatz","c":"food","m":"저녁","a":"비덴 (카를스플라츠)","lat":48.1993,"lng":16.3683,
 "t":"12/13 저녁 18:05 · 베트남 음식 · 오페라극장에서 도보 약 8분",
 "tip":"Paniglgasse 22. 일요일 12:30~21:00, 토요일 휴무 (Falter·Quandoo 기준, 가기 전 확인) · Quandoo 예약 가능 · 카를스플라츠역 U1로 중앙역 2정거장",
 "links":[{"t":"구글 지도","u":"https://maps.app.goo.gl/fDiBstCL6KCNp7L28"},{"t":"Quandoo 예약","u":"https://www.quandoo.at/en/place/ans-kitchen-karlsplatz-94078"}],
 "w":"An's Kitchen Karlsplatz"})
for p in P:
    if p['k']=='v-pho84': p['t']='베트남 쌀국수·분짜 · 일요일 영업 (12/13 저녁은 안스 키친으로 변경)'
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n: dict(time=t,k=k,note=n)
for d in I:
    if d['d']=='12/13':
        st=d['stops']; ks=[x['k'] for x in st]
        a=ks.index('v-opera')
        assert ks[a:]==['v-opera','v-albterrace','v-burggarten','v-heldenplatz','v-xm-mtp','v-pho84','v-rathaus','v-hotel'],ks[a:]
        st[a:]=[
         S('17:55','v-opera','국립도서관에서 도보 5분 · 조명 켜진 오페라극장 (사진만)'),
         S('18:05','v-ans','저녁 · 베트남 음식 (오페라극장에서 도보 약 8분) · 일요일 21시 마감이라 먼저 먹기'),
         S('19:10','v-albterrace','오페라극장으로 돌아와 알베르티나 테라스 · 오페라극장 전경 (릴스 코스 시작)'),
         S('19:30','v-burggarten','모차르트 동상'),
         S('19:45','v-heldenplatz','신왕궁 야경'),
         S('20:00','v-xm-mtp','링 도로 건너 박물관 사이 마켓'),
         S('20:30','v-rathaus','시청 광장 크리스마스 마켓 · 하트 나무 포토존'),
         S('21:30','v-hotel','트램 D로 숙소 복귀'),
        ]
save('vienna-itinerary.json',I,1)
print('ok')
