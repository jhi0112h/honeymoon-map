import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,P=load('budapest.json'); assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
s,I=load('budapest-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for p in P:
    if p['k']=='b-vaci':
        p['tip']+=' · 향수: 더글라스 (Váci utca 11/a, 월~토 10~20, 일 10~19) · 뮐러 드럭스토어 (Váci utca 16, 향수 코너가 커서 할인 상품 비교하기 좋음) · 두 곳이 거의 붙어 있음'
d=[x for x in I if x['d']=='12/18'][0]
for x in d['stops']:
    if x['k']=='b-vaci': x['note']='바치 거리 쇼핑 (실내 매장 위주) · 향수: 더글라스 (11/a)와 뮐러 (16) 가격 비교 · 헝가리는 부가세 27%라 비싸면 12/19 공항 면세점과 비교'
save('budapest.json',P,0); save('budapest-itinerary.json',I,1); print('ok')
