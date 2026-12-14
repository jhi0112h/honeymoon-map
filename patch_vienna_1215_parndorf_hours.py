import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s

for p in P:
    if p['k']=='v-parndorf':
        p['t']='12/15(화) 14:10~21:00 (폐장까지) · 빈 중앙역에서 기차 약 35분 · 안에 카페 자허'
        p['tip']=p['tip'].replace('월~수 09:00~20:00, 목·금 ~21:00, 토 ~18:00, 일요일 휴무 (ÖBB Plus 안내 기준, 12월 연장 영업 여부는 공식 사이트 확인). ',
            '월~금 09:00~21:00, 토 08:30~18:00, 일요일 휴무 (공식 사이트 기준, 12/15는 특별 영업시간 없음 · 12/24 ~13시, 12/25·26 휴무). 카페 자허 월~금 9~21시. ')
        assert '공식 사이트 기준' in p['tip']

day=[d for d in I if d['d']=='12/15'][0]
for st in day['stops']:
    if st['k']=='v-parndorf':
        st['note']=st['note'].replace('폐장(화요일 20:00)까지','폐장(21:00, 공식 사이트 기준)까지').replace('16:00쯤 카페 자허','16:30쯤 카페 자허 (카페도 21시까지)')
        assert '21:00' in st['note']
    if st['time']=='20:45' and st['k']=='v-hotel':
        st['time']='21:45'
        st['note']=st['note'].replace('20:00 폐장 후','21:00 폐장 후')

save('vienna.json',P,0); save('vienna-itinerary.json',I,1)
print('ok')
