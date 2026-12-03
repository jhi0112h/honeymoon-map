import json
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
P=L('paris.json')
if not any(p['k']=='p-corona' for p in P):
    i=[j for j,p in enumerate(P) if p['k']=='p-entrecote'][0]
    P.insert(i+1,{"k":"p-corona","n":"르 그랑 코로나","en":"Le Grand Corona","c":"food","m":"저녁","a":"샹젤리제",
      "lat":48.8645,"lng":2.3015,"t":"알마 광장 에펠탑 뷰 브라스리 · 3 place de l'Alma",
      "tip":"12/7 18:00 예약 완료 (OpenTable) · 허니문·에펠탑 뷰·19:15까지 나가야 한다고 메모 · 바토무슈 선착장 바로 앞 · 1인 약 31~50유로",
      "w":"Le Grand Corona Paris"})
S('paris.json',P)
I=L('paris-itinerary.json')
for day in I:
    if day['d']=='12/7':
        for s in day['stops']:
            if s['k']=='p-entrecote':
                s['k']='p-corona'; s['note']='저녁 · 르 그랑 코로나 18:00 예약 완료 (랑트르코트 예약 불가로 변경) · 19:15 나와서 선착장까지 도보 약 3분'
S('paris-itinerary.json',I,1)
R=L('reservations.json')
if not any(r['k']=='p-corona' for r in R):
    i=[j for j,r in enumerate(R) if r['k']=='p-bateaux'][0]
    R.insert(i,{"city":"paris","d":"12/7","time":"18:00","k":"p-corona","what":"르 그랑 코로나 저녁","st":"done",
      "note":"18:00 예약 완료 (OpenTable) · 랑트르코트 예약 불가로 변경 · 허니문·에펠탑 뷰 메모"})
S('reservations.json',R)
