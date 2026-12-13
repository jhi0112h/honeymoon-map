# 12/16 빈 출발일 아침: 카페 첸트랄 개점 시간 아침 식사 → 호텔 짐 → 10:27 기차
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/16':
        st=d['stops']; assert [x['k'] for x in st]==['v-hotel','v-hbf']
        d['title']='카페 첸트랄 아침 → 부다페스트'
        d['stops']=[
         {"time":"07:35","k":"v-hotel","note":"출발 (짐은 방에 두거나 체크아웃 후 리셉션에 맡기기) · 중앙역에서 U1 → 슈테판플라츠, U3 갈아타 헤렌가세(Herrengasse) 1정거장, 약 20분"},
         {"time":"08:00","k":"v-central","note":"아침 식사 · 개점 시간이라 줄 짧음 · 아치형 천장 · 08:55엔 나서기 (기차 10:27)"},
         {"time":"09:20","k":"v-hotel","note":"호텔로 돌아와 짐 챙기기 · 체크아웃 (11:00 마감) → 중앙역 도보 약 5분"},
         st[1],
        ]
save('vienna-itinerary.json',I,1)
s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
for p in P:
    if p['k']=='v-central':
        p['t']='아치형 천장의 전통 카페 · 12/16 08:00 아침'
        p['tip']='Herrengasse 14 (U3 헤렌가세역 바로 앞). 입장 대기 줄 있음. 아침 개점 직후가 한산 · 영업시간은 가기 전 확인'
        p.setdefault('links',[]).append({"t":"구글 지도","u":"https://www.google.com/maps/search/?api=1&query=Caf%C3%A9+Central+Herrengasse+14+Wien"})
save('vienna.json',P,0)
print('ok')
