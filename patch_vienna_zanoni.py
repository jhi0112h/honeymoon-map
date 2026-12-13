# 12/14 빈: 차노니 운트 차노니 (본점 루게크) 추가 · 마너 → 차노니 → 플라후타 (볼차일레 따라 같은 길)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='v-zanoni' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='v-demel'][0]
P.insert(i+1,{"k":"v-zanoni","n":"차노니 운트 차노니 (루게크 본점)","en":"Zanoni & Zanoni Lugeck","c":"cafe","a":"구시가 (슈테판플라츠)","lat":48.2092,"lng":16.3748,
 "t":"빈 대표 젤라또 · 12/14 18:00 저녁 전 한 스쿱",
 "tip":"Lugeck 7. 젤라또 + 케이크·커피 카페 · 영업 약 10:30~21:30 (겨울 영업 확인) · 부르크링점(Burgring 3)도 있음 · 페라리 젤라또(Annagasse 3) 대안",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Zanoni+%26+Zanoni+Lugeck+7+Wien"}],
 "w":"Zanoni & Zanoni"})
save('vienna.json',P,0)
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/14':
        st=d['stops']; ks=[x['k'] for x in st]; j=ks.index('v-manner'); assert ks[j+1]=='v-plachutta'
        st.insert(j+1,{"time":"18:00","k":"v-zanoni","note":"젤라또 한 스쿱 (마너에서 도보 3분) · 플라후타 가는 볼차일레 길 입구라 동선 그대로"})
        st[j+2]['note']=st[j+2]['note'].replace('마너에서 도보 약 10분','차노니에서 볼차일레 따라 도보 약 7분')
save('vienna-itinerary.json',I,1)
print('ok')
