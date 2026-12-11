# 12/11 드레스덴: 프라우엔 교회 다음 카몬다스 초콜릿 가게(초코 아이스크림) 추가, 이후 15분씩 조정
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('dresden.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='dd-camondas' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='dd-kreutzkamm'][0]
P.insert(i,{"k":"dd-camondas","n":"카몬다스 초콜릿 가게","en":"CAMONDAS Schokoladen-Kontor an der Frauenkirche","c":"cafe","a":"노이마르크트","lat":51.0517,"lng":13.7427,
  "t":"12/11 15:05 초코 아이스크림 · 프라우엔 교회 바로 옆",
  "tip":"An der Frauenkirche 20. 초콜릿 전문점 · 초코 아이스크림·핫초코·초콜릿 선물 · 영업 대체로 10시~21시 (출처마다 달라 확인)",
  "links":[{"t":"구글 지도","u":"https://maps.app.goo.gl/WstRMRoGeYXDLzkP8"}],
  "w":"Camondas Dresden"})
save('dresden.json',P,0)

s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=d['stops']; ks=[x['k'] for x in st]
        j=ks.index('dd-frauen'); assert ks[j:j+4]==['dd-frauen','dd-neumarkt-x','dd-fuersten','dd-bruehl']
        st.insert(j+1,{"time":"15:05","k":"dd-camondas","note":"초코 아이스크림 · 프라우엔 교회 바로 옆 초콜릿 가게"})
        T={'dd-neumarkt-x':'15:20','dd-fuersten':'15:35','dd-bruehl':'15:45'}
        for x in st:
            if x['k'] in T: x['time']=T[x['k']]
save('dresden-itinerary.json',I,1)
print('ok')
