# 예약 없이 가는 식사 장소마다 근처 대안 3곳씩 추가 (장소 카드 + 원래 장소 팁 + 일정 메모)
import json, sys, urllib.parse
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

ALT=sum((L(f) for f in sys.argv[1:]),[])
FILES={'paris':('paris.json','paris-itinerary.json','p-'),'prague':('places.json','itinerary.json',''),
       'dresden':('dresden.json','dresden-itinerary.json','dd-'),'vienna':('vienna.json','vienna-itinerary.json','v-'),
       'budapest':('budapest.json','budapest-itinerary.json','b-')}
# slot -> (city, day, 원래 장소 key, 일정에서 메모를 붙일 stop key들, 라벨)
SLOT={1:('paris','12/5','p-valdeurope',['p-valdeurope'],'12/5 저녁'),
      2:('paris','12/6','p-dvillage',['p-steakhouse','p-dvillage'],'12/6 저녁'),
      3:('paris','12/7','p-angelina',['p-angelina'],'12/7 브런치'),
      4:('paris','12/8','p-campana',['p-campana'],'12/8 점심'),
      5:('prague','12/9','kantyna',['kantyna'],'12/9 저녁'),
      6:('dresden','12/11','dd-gaense',['dd-gaense'],'12/11 점심'),
      7:('prague','12/12','kunst',['kunst'],'12/12 점심'),
      8:('vienna','12/15','v-naschmarkt',['v-naschmarkt'],'12/15 점심'),
      9:('budapest','12/18','b-forsale',['b-forsale'],'12/18 점심')}
WHY={1:'식당가 영업이 끝났거나 붐비면',2:'일요일 저녁 디즈니 빌리지가 붐비면',3:'안젤리나 대기 줄이 길면 (리볼리점은 예약 안 받음)',
     4:'캄파나 줄이 길면 (오르세 식당은 예약 안 받음)',5:'칸티나가 꽉 차면 (예약 안 받음, 19시부터 붐빔)',
     6:'겐제디프 예약이 안 됐거나 만석이면',7:'쿤스트할레 카페는 미술관 입장권이 있어야 들어갈 수 있어서',
     8:'노점이 붐비거나 앉아서 먹고 싶으면',9:'포세일 펍 줄이 길면'}

DB={c:L(v[0]) for c,v in FILES.items()}
byslot={}
for i,a in enumerate(ALT):
    city=a['city']; base=FILES[city][2]; tgt=SLOT[a['slot']][2]
    k=f"{base}alt{a['slot']}-{sum(1 for x in ALT[:i] if x['slot']==a['slot'])+1}"
    a['k']=k; byslot.setdefault(a['slot'],[]).append(a)
    P=DB[city]
    if any(p['k']==k for p in P): continue
    t0=next(p for p in P if p['k']==tgt)
    cafe=any(w in a['name_ko']+a['what'] for w in ('카페','Café','로스터리'))
    links=[{'t':'참고' if j else '공식/정보','u':u} for j,u in enumerate(a['source'])]
    links.append({'t':'구글 지도','u':'https://www.google.com/maps/search/?api=1&query='+urllib.parse.quote(a['name']+' '+a['address'])})
    place={'k':k,'n':a['name_ko'],'en':a['name'],'c':'cafe' if cafe else 'food','a':t0.get('a',''),
           'lat':a['lat'],'lng':a['lng'],
           't':f"{SLOT[a['slot']][4]} {t0['n']} 대안 · {a['walk']}",
           'tip':f"{WHY[a['slot']]} 대안. {a['what']} · 영업 {a['hours']} · {a['booking']} · {a['price']} · 주소 {a['address']}",
           'links':links}
    idx=max(j for j,p in enumerate(P) if p['k']==tgt or p['k'].startswith(f"{base}alt{a['slot']}-"))
    P.insert(idx+1,place)

for s,alts in byslot.items():
    city,day,tgt,stops,lab=SLOT[s]; names=' · '.join(a['name_ko'] for a in alts)
    P=DB[city]
    t0=next(p for p in P if p['k']==tgt)
    if '대안 (근처):' not in t0.get('tip',''):
        t0['tip']=(t0.get('tip','')+f" · 대안 (근처): {names}").lstrip(' ·')
    I=L(FILES[city][1])
    for d in I:
        if d['d']!=day: continue
        for st in d['stops']:
            if st['k'] in stops and '대안 (근처):' not in st.get('note',''):
                st['note']=(st.get('note','')+f" · 대안 (근처): {names}").lstrip(' ·')
    S(FILES[city][1],I,1)
for c,v in FILES.items(): S(v[0],DB[c])
print('added',len(ALT))
