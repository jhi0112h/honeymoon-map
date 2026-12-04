import json
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
P=L('paris.json')
if not any(p['k']=='p-popolare' for p in P):
    i=[j for j,p in enumerate(P) if p['k']=='p-chartier'][0]
    P.insert(i+1,{"k":"p-popolare","n":"피제리아 포포라레","en":"Pizzeria Popolare","c":"food","m":"저녁","a":"오페라",
      "lat":48.8686,"lng":2.3436,"t":"빅 마마 그룹의 나폴리 피자집 · 111 rue Réaumur",
      "tip":"12/8 18:45 예약 완료 (SevenRooms) · 테이블은 15분까지 잡아 둠, 인원 변경 불가 · 라파예트에서 도보 약 15분",
      "w":"Pizzeria Popolare Paris"})
S('paris.json',P)
I=L('paris-itinerary.json')
for day in I:
    if day['d']=='12/8':
        for s in day['stops']:
            if s['k']=='p-chartier':
                s['k']='p-popolare'; s['note']='저녁 · 피제리아 포포라레 18:45 예약 완료 (샤르티에 예약 불가로 변경)'
S('paris-itinerary.json',I,1)
R=L('reservations.json')
if not any(r['k']=='p-popolare' for r in R):
    i=max(j for j,r in enumerate(R) if r['city']=='paris')
    R.insert(i+1,{"city":"paris","d":"12/8","time":"18:45","k":"p-popolare","what":"피제리아 포포라레 저녁","st":"done",
      "note":"18:45 예약 완료 (SevenRooms) · 확인 메일 발송됨 · 샤르티에 예약 불가로 변경"})
S('reservations.json',R)
