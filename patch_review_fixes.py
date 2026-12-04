# 12/4 전체 일정 점검 반영: 12/5 도착 시간, 12/6 아침 아울렛→점심 디즈니→밤 쇼, 12/7 오랑주리-코로나 겹침,
# 12/11 프라하 귀가 시간, 12/13 IF 카페 9시 개점, 12/15 쇤브룬 출발 시간, 뉴욕 카페 예약 항목 정리
import json, os, sys
def L(f): return json.load(open(f,encoding='utf-8'))
def S(f,d,ind=0): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

DAY6=[
 {"time":"09:45","k":"p-moxy","note":"출발 · 아울렛은 숙소 바로 옆 (도보 약 5분)"},
 {"time":"10:00","k":"p-vallee","note":"라발레 빌리지 아울렛 10:00~11:30 (10시 개장)"},
 {"time":"11:40","k":"p-moxy","note":"쇼핑한 짐 숙소에 두기"},
 {"time":"12:15","k":"p-fiveguys","note":"점심 · 파이브가이즈 (역에서 파크 가는 길 디즈니 빌리지 초입) · 예약 없이 카운터 주문 · 숙소에서 RER A 한 정거장 또는 도보 약 20분"},
 {"time":"13:00","k":"p-daw","note":"디즈니 입장 (보안검색) · 어드벤처 월드부터 → 라따뚜이 어드벤처 → 월드 오브 프로즌 아렌델 마을 · 16:15쯤 디즈니랜드 파크로 (입구끼리 도보 5분)"},
 {"time":"16:45","k":"p-disney","note":"메인 스트리트 크리스마스 조명·퍼레이드 (시간은 앱 확인)"},
 {"time":"17:30","k":"p-disney","note":"해 진 뒤 피터팬 → 성·용의 동굴 → 앨리스의 미로 (낮보다 대기 짧은 편 · 꼭 탈 기구는 프리미어 액세스 고려, 상세 일정 버튼 참고)"},
 {"time":"19:45","k":"p-dvillage","note":"저녁 · 디즈니 빌리지 식당가 · 대안 (근처): 브라세리 로잘리 · 더 로열 펍 · 카사 줄리아"},
 {"time":"21:00","k":"p-disney","note":"성 야간 쇼 (폐장 시간에 맞춰 열림, 정확한 시간은 당일 앱 확인)"},
 {"time":"22:00","k":"p-moxy","note":"쇼 끝나고 숙소 복귀 (RER A 한 정거장)"},
]

def setstop(stops,k,time=None,note=None,opt=None,match_time=None):
    for s in stops:
        if s['k']==k and (match_time is None or s.get('time')==match_time):
            if time is not None: s['time']=time
            if note is not None: s['note']=note
            if opt is False: s.pop('opt',None)
            return
    raise SystemExit(f'stop not found {k} {match_time}')

# 파리
I=L('paris-itinerary.json')
for d in I:
    if d['d']=='12/5':
        setstop(d['stops'],'p-moxy','20:30','우버 또는 공인 택시로 이동 (입국·짐 찾기 약 1시간 + 이동 약 40~50분) · 체크인')
        setstop(d['stops'],'p-valdeurope','20:45')
    if d['d']=='12/6':
        d['stops']=[dict(s) for s in DAY6]
    if d['d']=='12/7':
        setstop(d['stops'],'p-orangerie',note='15:00~16:30 (티켓 예약 완료 · 마지막 입장 17:15, 18시 폐관) · 나와서 콩코르드 광장 → 센강변 따라 알마 광장까지 산책 (약 2km, 40분) 또는 택시')
S('paris-itinerary.json',I,1)

# 디즈니 상세 일정
D=L('disney.json')
D['facts']=[f if not f.startswith('12/6은 일요일') else '12/6은 일요일이라 붐빔 → 오전은 아울렛, 12:15 입장 후 인기 기구는 해 진 뒤로. 일몰 16:55 전후' for f in D['facts']]
old={x['what']:x for x in D['timeline']}
def T(t,park,what,note): return {"t":t,"park":park,"what":what,"note":note}
D['timeline']=[
 T('09:45','이동','숙소 출발 → 아울렛','아울렛은 숙소 바로 옆 (도보 약 5분)'),
 T('10:00','라발레 빌리지','라발레 빌리지 아울렛','10시 개장 · 11:30까지 쇼핑'),
 T('11:40','이동','숙소에 쇼핑 짐 두기','가방은 작게 해서 파크로'),
 T('12:15','디즈니 빌리지','점심 · 파이브가이즈','RER A로 마른라발레-셰시 한 정거장(약 3분) 또는 도보 약 20분 · 역에서 파크 가는 길 디즈니 빌리지 초입 · 예약 없이 카운터 주문 · 토핑 무료'),
 T('13:00','디즈니 어드벤처 월드','입장 · 보안검색 · 앱 준비','먹고 바로 입장 · 앱에서 대기 시간 확인'),
 T('13:15','디즈니 어드벤처 월드','라따뚜이 어드벤처',old.get('라따뚜이 어드벤처',{}).get('note','파리가 원조인 트랙리스 4D 다크 라이드 · 낙하 없음')),
 T('14:15','디즈니 어드벤처 월드','월드 오브 프로즌 · 아렌델 마을',old.get('월드 오브 프로즌 · 아렌델 마을',{}).get('note','해 질 무렵 마을 조명')),
 T('16:15','이동','디즈니랜드 파크로','두 파크 입구가 걸어서 5분'),
 T('16:45','디즈니랜드 파크','메인 스트리트 크리스마스 조명 · 퍼레이드',old.get('메인 스트리트 크리스마스 조명 · 퍼레이드',{}).get('note','퍼레이드 시간은 앱 확인')),
 T('17:30','디즈니랜드 파크','피터팬 플라이트','낮엔 대기 60분 넘는 인기 기구 · 해 진 뒤가 낮보다 짧은 편 · 꼭 타려면 프리미어 액세스 고려'),
 T('18:10','디즈니랜드 파크','잠자는 숲속의 공주 성 + 용의 동굴',old.get('잠자는 숲속의 공주 성 + 용의 동굴',{}).get('note','★파리 전용')),
 T('18:40','디즈니랜드 파크','(선택) 앨리스의 미로 → 잇츠 어 스몰 월드',"야외 미로라 운영 시간은 앱 확인 · 스몰 월드는 크리스마스 버전"),
 T('19:30','이동','디즈니 빌리지로','파크 입구 광장에서 도보 약 5분 · 재입장 가능한 티켓인지 확인'),
 T('19:45','디즈니 빌리지','저녁 · 디즈니 빌리지 식당가','더 스테이크하우스(앱 예약) 또는 대안: 브라세리 로잘리 · 더 로열 펍 · 카사 줄리아'),
 T('21:00','디즈니랜드 파크','성 야간 쇼','폐장 시간에 맞춰 열리는 불꽃·드론·프로젝션 쇼 · 정확한 시간은 당일 앱 확인 · 다시 입장해서 성 앞 자리 잡기'),
 T('22:00','이동','숙소 복귀','쇼 끝나고 RER A 한 정거장'),
]
for f in D['food']:
    if f['n'].startswith('파이브가이즈'):
        f['when']='점심 12:15'
        f['tip']=f['tip'].replace('재입장 보안검색 시간 감안','먹고 바로 어드벤처 월드 입장')
def dump_disney(D):  # 원래 파일처럼 키마다 한 줄, 배열은 항목마다 한 줄(압축 구분자)
    J=lambda v: json.dumps(v,ensure_ascii=False,separators=(',',':'))
    out=['{']; items=list(D.items())
    for i,(k,v) in enumerate(items):
        end=',' if i<len(items)-1 else ''
        if isinstance(v,list):
            out.append(f'{J(k)}:[')
            out+=[' '+J(e)+(',' if j<len(v)-1 else '') for j,e in enumerate(v)]
            out.append(']'+end)
        else: out.append(f'{J(k)}:{J(v)}{end}')
    out.append('}')
    return '\n'.join(out)+'\n'
_orig=open('disney.json',encoding='utf-8').read()
assert dump_disney(json.loads(_orig))==_orig, 'disney.json 형식이 예상과 다름'
open('disney.json','w',encoding='utf-8').write(dump_disney(D))

# 프라하
I=L('itinerary.json')
for d in I:
    if d['d']=='12/11':
        setstop(d['stops'],'bredov','22:15','드레스덴 19:50 버스는 약 21:55 프라하 도착 (버스 티켓에서 도착 시간 확인) · 출출하면 숙소 옆 늦은 식사 (선택, 마감 시간 확인)')
        setstop(d['stops'],'hotel','23:00',match_time='22:30')
    if d['d']=='12/13':
        setstop(d['stops'],'hotel','08:45','체크아웃(10:00 마감) 하고 짐 맡기기 · 짐 보관 가능 여부 미리 확인',match_time='08:15')
        setstop(d['stops'],'ifcafe','09:00','아침 겸 디저트 · 마사리치카점은 주말 9시 개점 (숙소에서 도보 약 10분)')
        setstop(d['stops'],'riegrovy','09:50','아침 공원 산책 (짧게 15분) · 언덕에서 프라하 성 스카이라인 (카페에서 도보 약 20분 · 트램 이용 가능)')
        setstop(d['stops'],'mucha','10:30','무하 박물관 · 50분 (공원에서 도보 약 25분 또는 트램 · 공원을 건너뛰면 카페에서 도보 약 15분)')
        setstop(d['stops'],'xm-wen','11:20','마지막 마켓 산책·기념품 (도보 3분, 15분)')
        setstop(d['stops'],'hotel','11:40',match_time='11:30')
S('itinerary.json',I,1)

# 빈
I=L('vienna-itinerary.json')
for d in I:
    if d['d']=='12/15':
        setstop(d['stops'],'v-hotel','08:15','출발 · 지하철로 쇤브룬역 약 30분 + 역에서 궁전 입구 도보 약 10분 (9:00 시간 지정 투어)',match_time='08:30')
S('vienna-itinerary.json',I,1)

# 예약 목록: 뉴욕 카페
R=L('reservations.json')
for r in R:
    if r['k']=='b-newyork' and r['d']=='12/18':
        r.update({'time':'08:30','st':'none','note':'12/18(금) 온라인 예약 자리 없음 (12/4 확인) · 예약 없이 08:30 아침, 7~9시가 대기 가장 짧음'})
S('reservations.json',R)

# 공유 DB 편집본(planEdit:paris)의 12/6 을 같은 일정으로 바꾼 put_state 요청 생성 (공유 코드는 TRIP_CODE 환경 변수)
if len(sys.argv)>2:
    st=json.load(open(sys.argv[1]))
    pe=json.loads(next(r['value'] for r in st if r['key']=='planEdit:paris'))
    pe['12/6']=[dict(s) for s in DAY6]
    open(sys.argv[2],'w').write(json.dumps({"p_code":os.environ.get('TRIP_CODE',''),"p_key":"planEdit:paris","p_value":json.dumps(pe,ensure_ascii=False)},ensure_ascii=False))
