# 12/11 드레스덴 점심을 낀도(베트남)로 변경, 간제디프·조피엔켈러는 대안
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('dresden.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='dd-kinhdo' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='dd-sophien'][0]
P.insert(i,{"k":"dd-kinhdo","n":"낀도 (베트남 음식)","en":"Kinh Do","c":"food","m":"점심","a":"알트슈타트","lat":51.0494,"lng":13.7401,
 "t":"12/11 점심 · 알트마르크트 바로 옆 베트남 식당",
 "tip":"Weiße Gasse 4. 쌀국수·분짜 등 베트남 요리, 점심 메뉴 있음 · 후기 평 좋음 · 영업시간은 가기 전 확인",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Kinh+Do+Wei%C3%9Fe+Gasse+4+Dresden"}],
 "w":"Kinh Do Dresden"})
save('dresden.json',P,0)
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=d['stops']; ks=[x['k'] for x in st]
        j=ks.index('dd-gaense'); assert ks[j+1]=='dd-sophien'
        st[j]={"time":"13:15","k":"dd-gaense","note":"점심 대안 · 작센 전통 요리 · 예약 없이","opt":True}
        st.insert(j,{"time":"13:15","k":"dd-kinhdo","note":"점심 · 베트남 음식 (쌀국수 등) · 알트마르크트 옆 골목 · 대안: 간제디프·조피엔켈러 (아래)"})
save('dresden-itinerary.json',I,1)
print('ok')
