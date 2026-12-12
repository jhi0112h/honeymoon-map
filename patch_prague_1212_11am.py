# 12/12 프라하: 11시 출발로 전체 재조정 (성 내부 16시 마감, 스트라호프 12~13시 점심 휴관, 코토크루도 18:45 고정)
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
S=lambda t,k,n,o=False: dict(time=t,k=k,note=n,**({'opt':True} if o else {}))
NEW=[
 S('11:00','hotel','출발 · 트램 22번 (I. P. Pavlova) → 포호르젤레츠(Pohořelec) 하차, 갈아타기 없이 약 25~30분'),
 S('11:35','strahov','도서관 먼저 (12~13시 점심 휴관이라 12시 전에) · 25분'),
 S('12:05','loreta','외관만 보고 성 쪽으로 (도보 5분, 종 연주는 매시 정각)'),
 S('12:15','sbux','성 입구 테라스 전망 사진만',True),
 S('12:25','castle','입장(보안검색) → 구왕궁 → 성 이르지 바실리카 (통합권) · 13:00 정문 근위병 교대(소규모) 지나가며 보기 · 내부는 16시 마감'),
 S('13:05','vitus','스테인드글라스 (무하 창·장미창·최후의 심판 창) · 햇빛 드는 시간'),
 S('13:55','golden','황금소로 22번지'),
 S('14:20','xm-castle','성 이르지 광장 크리스마스 마켓',True),
 S('14:35','stairs','옛 성 계단 파노라마 → 하산'),
 S('14:55','nicholas','말라스트라나 광장 · 성 니콜라스 (지나가는 길)',True),
 S('15:15','savoy','늦은 점심 겸 디저트 · 브런치 메뉴 + 사과 슈트루델 (토요일이라 예약 추천) · 대안: 쿤스트할레 카페'),
 S('16:20','xm-kampa','사보이에서 도보 약 10분 · 캄파 크리스마스 마켓 · 체르토프카 물레방아 (해 진 뒤 조명)'),
 S('16:55','lennon','존 레논 벽 (캄파 바로 옆)'),
 S('17:05','cihelna','강변에서 조명 켜진 카를교 옆모습 · 카프카 박물관 마당'),
 S('17:35','dancing','조명 켜진 외관 · 시간 되면 꼭대기 글래스 바 (도보 약 25분, 빠듯하면 생략)',True),
 S('18:15','national','국립극장 · 레기 다리에서 프라하 성 야경 · 강변 따라 코토크루도까지 도보 약 13분',True),
 S('18:45','cotto','저녁 (18:45 예약 완료) · 포시즌스 호텔 강변 이탈리안 코토크루도 (창가석·허니문 메모)'),
 S('20:35','charles','디너 후 카를교 야경 산책 (식당에서 도보 약 3분)'),
 S('21:05','heming','2차 칵테일 (카를교에서 도보 약 6분)',True),
 S('22:00','hotel',''),
]
for d in I:
    if d['d']=='12/12':
        old={x['k'] for x in d['stops']}; assert old-{x['k'] for x in NEW}=={'kunst'}, old-{x['k'] for x in NEW}
        d['stops']=NEW
save('itinerary.json',I,1)
s,R=load('reservations.json'); assert json.dumps(R,ensure_ascii=False,indent=0)+'\n'==s
for r in R:
    if r.get('d')=='12/12' and r['k']=='castle': r['time']='12:25'
    if r.get('d')=='12/12' and r['k']=='savoy': r['time']='15:15'; r['note']='토요일이라 예약 추천 · 늦은 점심 겸'
save('reservations.json',R,0)
print('ok')
