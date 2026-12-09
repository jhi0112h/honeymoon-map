# 빈 벨베데레 마켓: 운영 2026.11.20~12.31 (빈 시청 행사 안내)로 정정, 12/14 저녁 플라후타 뒤 귀갓길 야경으로 추가
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-xm-belv':
        p['t']='K&K 크리스마스 마켓 · 2026.11.20~12.31 · 상궁 앞 · 12/14 20:05~21:00 야경'
        p['tip']='조명 켜진 벨베데레 상궁과 연못을 배경으로 한 마켓. 시청 광장보다 작은 중간 규모. 21시쯤 마감(행사 안내 기준, 요일마다 10~11시 오픈) · 트램 D 슐로스 벨베데레 정류장 바로 앞 · 숙소까지 도보 약 10분'
        p.setdefault('links',[]).append({"t":"빈 시청 행사 안내","u":"https://www.wien.gv.at/veranstaltungen/k-k-weihnachtsmarkt-belvedere"})
    if p['k']=='v-plachutta' and '19:00' in p.get('t',''):
        p['t']=p['t'].replace('19:00','18:15')
save('vienna.json',P,0)

s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]
        assert ks[-2:]==['v-plachutta','v-hotel']
        st[-2]={"time":"18:15","k":"v-plachutta","note":"저녁 · 타펠슈피츠 18:15~19:45 (예약할 때 18:15로, 늦은 점심이라 가볍게) · 마너에서 도보 약 10분"}
        st[-1:]=[{"time":"20:05","k":"v-xm-belv","note":"벨베데레 마켓 야경 20:05~21:00 · 플라후타에서 링 도로(슈베르트링) 정류장까지 도보 약 7분 → 트램 D로 슐로스 벨베데레 정류장 · 조명 켜진 상궁과 연못"},
                 {"time":"21:10","k":"v-hotel","note":"마켓에서 숙소까지 도보 약 10분 (또는 트램 D 중앙역)"}]
        d['title']=d['title'] if '벨베데레' in d['title'] else d['title']
    if d['d']=='12/13':
        assert not any(x['k']=='v-xm-belv' for x in d['stops'])
save('vienna-itinerary.json',I,1)

s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r['k']=='v-plachutta': r['time']='18:15'; r['note']='예약 추천 · 18:15 (뒤에 벨베데레 마켓 야경)'
save('reservations.json',R,0)
print('ok')
