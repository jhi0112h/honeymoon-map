# 12/6 디즈니랜드 날 오전 라발레 빌리지 아울렛 일정 취소 → 숙소에서 바로 점심·디즈니로
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

# 디즈니 상세 일정 (한 줄짜리 항목 형식 유지 위해 텍스트 치환)
txt=open('disney.json',encoding='utf-8').read()
for a,b in [
 ('오전은 아울렛, 12:15 입장 후','오전은 숙소에서 여유 있게, 점심 먹고 13:00 입장 후'),
 (' {"t":"09:45","park":"이동","what":"숙소 출발 → 아울렛","note":"아울렛은 숙소 바로 옆 (도보 약 5분)"},\n',
  ' {"t":"11:50","park":"이동","what":"숙소 출발 → 디즈니 빌리지","note":"RER A로 마른라발레-셰시 한 정거장(약 3분) 또는 도보 약 20분 · 아울렛 일정은 취소"},\n'),
 (' {"t":"10:00","park":"라발레 빌리지","what":"라발레 빌리지 아울렛","note":"10시 개장 · 11:30까지 쇼핑"},\n',''),
 (' {"t":"11:40","park":"이동","what":"숙소에 쇼핑 짐 두기","note":"가방은 작게 해서 파크로"},\n',''),
]:
    assert txt.count(a)==1,a; txt=txt.replace(a,b)
json.loads(txt); open('disney.json','w',encoding='utf-8').write(txt)

# 날짜별 동선
s,I=load('paris-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/6':
        d['title']='디즈니랜드 파리'
        st=d['stops']
        assert [x['time'] for x in st[:3]]==['09:45','10:00','11:40']
        d['stops']=[{"time":"11:50","k":"p-moxy","note":"출발 · RER A 한 정거장(마른라발레-셰시) 또는 도보 약 20분 · 오전 아울렛 일정은 취소"}]+st[3:]
save('paris-itinerary.json',I,1)

# 장소 카드는 남기고 설명만 수정
s,P=load('paris.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='p-vallee': p['t']='숙소 근처 쇼핑 (12/6 일정은 취소)'
save('paris.json',P,0)
print('ok')
