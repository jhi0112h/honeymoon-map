# 12/11 드레스덴: 강 건너는 동선(아우구스투스 다리·쾨니히스우퍼) 제외, 구시가 쪽에서만
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=[x for x in d['stops'] if x['k'] not in ('dd-bridge','dd-koenigsufer')]
        assert len(st)==len(d['stops'])-2
        T={'dd-bruehl':('15:50','일몰 15:55 · 유럽의 발코니 · 16:20까지 머물며 조명 켜지는 강 건너 야경 감상 (다리 안 건넘)'),
           'dd-hofkirche':('16:25','궁정 대성당 (테라스에서 바로)'),
           'dd-semper':('16:35','조명 켜진 오페라하우스'),
           'dd-zwinger':('16:45','츠빙거 안뜰·회랑 야경'),
           'dd-stallhof':('17:20','횃불 켜진 중세 마켓 · 여유 있게'),
           'dd-kreutzkamm':('18:10','슈톨렌 선물 구입 + 커피')}
        for x in st:
            if x['k'] in T:
                x['time'],x['note']=T[x['k']]
                x.pop('opt',None) if x['k']=='dd-hofkirche' else None
        d['stops']=st
        print([(x['time'],x['k']) for x in st])
save('dresden-itinerary.json',I,1)
