# 12/11 드레스덴 점심을 한스 임 글뤼크(알트마르크트)로 변경, 낀도·간제디프·조피엔켈러는 대안
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('dresden.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
assert not any(p['k']=='dd-hig' for p in P)
i=[j for j,p in enumerate(P) if p['k']=='dd-kinhdo'][0]
P.insert(i,{"k":"dd-hig","n":"한스 임 글뤼크 (수제버거)","en":"Hans im Glück Dresden Altmarkt","c":"food","m":"점심","a":"알트마르크트","lat":51.0503,"lng":13.7372,
 "t":"12/11 점심 · 슈트리첼 마켓 바로 앞 수제버거",
 "tip":"Altmarkt 24. 독일 수제버거 체인, 자작나무 숲 인테리어 · 버거 단품 약 €11~12.5, 세트 €15~21 (점심 세트 있으면 더 저렴) · 2인 약 €30~45 · 서빙 식당이라 팁 5~10%",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Hans+im+Gl%C3%BCck+Altmarkt+24+Dresden"}],
 "w":"Hans im Glück Burgergrill"})
for p in P:
    if p['k']=='dd-kinhdo': p['t']='12/11 점심 대안 · 알트마르크트 바로 옆 베트남 식당'
save('dresden.json',P,0)
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=d['stops']; ks=[x['k'] for x in st]
        j=ks.index('dd-kinhdo')
        st[j]={"time":"13:15","k":"dd-kinhdo","note":"점심 대안 · 베트남 음식 (쌀국수 등) · 알트마르크트 옆 골목","opt":True}
        st.insert(j,{"time":"13:15","k":"dd-hig","note":"점심 · 수제버거 · 알트마르크트 (슈트리첼 마켓 바로 앞) · 대안: 낀도·간제디프·조피엔켈러 (아래)"})
save('dresden-itinerary.json',I,1)
print('ok')
