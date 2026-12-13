# 12/13 빈 첫날 저녁: 포 84 (베트남) 추가 · 마리아 테레지엔 광장 → 포 84 → 시청 광장 마켓
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-pho84' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-meissl'][0]
P.insert(i,{"k":"v-pho84","n":"포 84 (베트남 쌀국수)","en":"Pho 84 Neubaugasse","c":"food","m":"저녁","a":"노이바우 (7구)","lat":48.2003,"lng":16.3497,
 "t":"12/13 저녁 · 베트남 쌀국수·분짜 · 일요일 영업",
 "tip":"노이바우가세. 일요일 13~22시 (Falter 기준, 가기 전 확인) · 마리아 테레지엔 광장 마켓에서 도보 약 10분",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Pho+84+Neubaugasse+Wien"},{"t":"Falter","u":"https://www.falter.at/lokal/7655/pho-84"}],
 "w":"Pho 84 Wien"})
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/13':
        st=d['stops']; ks=[x['k'] for x in st]; j=ks.index('v-xm-mtp'); assert ks[j+1]=='v-rathaus'
        st[j]['note']='링 도로 건너 박물관 사이 마켓 (15분)'
        st.insert(j+1,{"time":"19:15","k":"v-pho84","note":"저녁 · 베트남 쌀국수·분짜 (마켓에서 도보 약 10분, 일요일 22시까지)"})
        st[j+2]['time']='20:30'; st[j+2]['note']='시청 광장 크리스마스 마켓 · 하트 나무 포토존 (포 84에서 도보 약 15분)'
        st[j+3]['time']='21:30'
save('vienna-itinerary.json',I,1)
print('ok')
