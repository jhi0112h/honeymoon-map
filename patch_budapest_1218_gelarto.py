import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
assert not any(p['k']=='b-gelarto' for p in P)
i=[p['k'] for p in P].index('b-xm-basilica')+1
P.insert(i,{"k":"b-gelarto","n":"젤라르토 로사 (장미 젤라또)","en":"Gelarto Rosa Szent István tér 3","c":"cafe","a":"페스트 (대성당 앞 광장)","lat":47.50016,"lng":19.05307,
 "t":"장미 꽃잎 모양으로 담아 주는 젤라또 · 대성당 정면 광장",
 "tip":"Szent István tér 3 · 매일 11:00~22:00 (지도 데이터) · 여러 맛 골라 꽃잎처럼 쌓아 줌 · 대성당 마켓과 붙어 있음",
 "links":[{"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Gelarto%20Rosa%20Szent%20Istv%C3%A1n%20t%C3%A9r%203%20Budapest"}],"w":"Gelarto Rosa Szent István tér 3"})
d=[x for x in I if x['d']=='12/18'][0]; st=d['stops']
j=[x['k'] for x in st].index('b-xm-basilica')
st[j]['note']='대성당 크리스마스 마켓 (어제 못 본 곳) · 20:00 정시 외벽 프로젝션 쇼'
st.insert(j+1,{"time":"19:45","k":"b-gelarto","note":"장미 모양 젤라또 · 대성당 바로 앞이라 먹으면서 20:00 프로젝션 쇼 보기 · 20:10엔 선착장으로 (도보 약 12분, 20:25까지 도착)"})
save('budapest.json',P,0); save('budapest-itinerary.json',I,1)
print([(x['time'],x['k']) for x in st])
