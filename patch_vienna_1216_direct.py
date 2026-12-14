import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
day=[d for d in I if d['d']=='12/16'][0]
day['title']='빈 → 부다페스트 (아침 없이 바로 역으로)'
hbf=[st for st in day['stops'] if st['k']=='v-hbf'][0]
day['stops']=[
 {"time":"09:45","k":"v-hotel","note":"여유 있게 짐 챙기고 체크아웃 (11:00 마감) → 중앙역 도보 약 5분"},
 hbf,
]
save('vienna-itinerary.json',I,1)
print('ok')
