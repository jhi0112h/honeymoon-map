# 12/12 프라하: 점심을 12:00 스트라호프 수도원 양조장으로 앞당김 (도서관 점심 휴관 시간 활용), 사보이는 디저트로
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
NEW=[
 S('11:00','hotel','출발 · 트램 22번 (I. P. Pavlova) → 포호르젤레츠(Pohořelec) 하차, 갈아타기 없이 약 25~30분'),
 S('11:35','strahov','도서관 먼저 (12~13시 점심 휴관이라 12시 전에) · 25분'),
 S('12:00','strbrew','점심 · 수도원 바로 안 양조장 레스토랑 · 체코 음식 + 수도원 맥주 (성 노르베르트) · 도서관에서 도보 1분'),
 S('12:55','loreta','도보 5분 · 13시 정각 종 연주'),
 S('13:10','sbux','성 입구 테라스 전망 사진만',True),
 S('13:20','castle','입장(보안검색) → 구왕궁 → 성 이르지 바실리카 (통합권) · 내부는 16시 마감'),
 S('14:00','vitus','스테인드글라스 (무하 창·장미창·최후의 심판 창)'),
 S('14:45','golden','황금소로 22번지'),
 S('15:10','xm-castle','성 이르지 광장 크리스마스 마켓',True),
 S('15:25','stairs','옛 성 계단 파노라마 (해 질 녘) → 하산'),
 S('15:45','nicholas','말라스트라나 광장 · 성 니콜라스 (지나가는 길)',True),
 S('16:05','savoy','디저트 타임 · 사과 슈트루델+커피 (토요일이라 예약 추천)'),
 S('16:55','xm-kampa','사보이에서 도보 약 10분 · 캄파 크리스마스 마켓 · 체르토프카 물레방아 (조명)'),
 S('17:25','lennon','존 레논 벽 (캄파 바로 옆)'),
 S('17:35','cihelna','강변에서 조명 켜진 카를교 옆모습 · 카프카 박물관 마당'),
 S('18:00','national','레기 다리 건너며 프라하 성 야경 · 국립극장 → 강변 따라 코토크루도까지 도보 약 13분 (빠듯하면 카를교로 바로 건너 식당으로)',True),
 S('18:45','cotto','저녁 (18:45 예약 완료) · 포시즌스 호텔 강변 이탈리안 코토크루도 (창가석·허니문 메모)'),
 S('20:35','charles','디너 후 카를교 야경 산책 (식당에서 도보 약 3분)'),
 S('21:05','heming','2차 칵테일 (카를교에서 도보 약 6분)',True),
 S('22:00','hotel',''),
]
for d in I:
    if d['d']=='12/12':
        diff={x['k'] for x in d['stops']}-{x['k'] for x in NEW}; assert diff=={'dancing'},diff
        d['stops']=NEW
save('itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r.get('d')=='12/12' and r['k']=='castle': r['time']='13:20'
    if r.get('d')=='12/12' and r['k']=='savoy': r['time']='16:05'; r['note']='토요일이라 예약 추천 · 디저트'
save('reservations.json',R,0)
print('ok')
