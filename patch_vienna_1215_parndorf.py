import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')

s,P=load('vienna.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('vienna-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s

for p in P:
    if p['k']=='v-parndorf':
        p['t']='12/15(화) 14:10~20:00 (폐장까지) · 빈 중앙역에서 기차 약 35분 · 안에 카페 자허'
        p['tip']=('월~수 09:00~20:00, 목·금 ~21:00, 토 ~18:00, 일요일 휴무 (ÖBB Plus 안내 기준, 12월 연장 영업 여부는 공식 사이트 확인). '
                  '가는 법: 빈 중앙역 → 파른도르프 오르트역 기차 약 35분 (ÖBB 앱, 1인 편도 약 €6~13) → 역 버스로 약 6분. '
                  '패션 패스포트: 기차표를 게스트 서비스에 보여주면 참여 매장 추가 10% 할인 (다른 프로모션과 중복 불가). '
                  '아웃렛 한가운데 카페 자허 파빌리온(원조 자허토르테) + 자허 매장(토르테 포장). 비EU 거주자는 택스 리펀드 서류 챙기기')
        p['links'].insert(1,{"t":"ÖBB Plus: 기차표로 패션 패스포트 10% 할인","u":"https://www.oebb.at/en/tickets-kundenkarten/freizeit-urlaub/oebb-plus/burgenland/designer-outlet-parndorf"})

day=[d for d in I if d['d']=='12/15'][0]
for st in day['stops']:
    if st['k']=='v-parndorf':
        st['note']=('폐장(화요일 20:00)까지 쇼핑 · 12:50 베스트반호프에서 18번 트램으로 중앙역(약 15분) → 13:20쯤 기차로 파른도르프 오르트역(약 35분, ÖBB 앱에서 미리 구매) → 역 버스로 약 6분 · '
                    '도착하면 게스트 서비스에 기차표 보여주고 패션 패스포트(추가 10% 할인) 받기 · 16:00쯤 카페 자허에서 자허토르테 · 점심·저녁은 아웃렛 안에서 · 자허 매장에서 토르테 포장도 가능')
    if st['time']=='21:45' and st['k']=='v-hotel':
        st['time']='20:45'
        st['note']='20:00 폐장 후 역 버스로 파른도르프 오르트역 → 기차로 중앙역(약 35분, 막차·배차 ÖBB 앱 확인) → 숙소 도보 5분 · 짐 많으면 우버·택시 약 40분'

save('vienna.json',P,0); save('vienna-itinerary.json',I,1)
print('ok')
