# 12/11 드레스덴: 버스 지연으로 점심 15:10 종료 → 낮 마켓 생략, 일몰 전까지 동선 압축
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=d['stops']
        first=[x for x in st if x['k']=='dd-striezel'][0]
        assert first['time']=='14:15'; st.remove(first)
        for x in st:
            if x['k'] in ('dd-hig','dd-kinhdo','dd-gaense','dd-sophien'): x['time']='14:15'
            if x['k']=='dd-hig': x['note']='점심 (버스 지연으로 ~15:10 종료) · 점심 세트(Mittagsmenü, 17시까지) = 버거값 + €8.90 · 낮 마켓은 생략, 저녁에 다시 옴'
        T={'dd-frauen':('15:15','프라우엔 교회 내부 (무료) · 15분만 · 행사로 닫혀 있으면 패스'),
           'dd-camondas':('15:30',None),'dd-neumarkt-x':('15:40','교회 배경 마켓 사진 (지나가며)'),
           'dd-fuersten':('15:45','군주의 행렬 벽화 (지나가며)'),'dd-bruehl':('15:50','일몰 15:55 · 유럽의 발코니')}
        for x in st:
            if x['k'] in T:
                x['time']=T[x['k']][0]
                if T[x['k']][1]: x['note']=T[x['k']][1]
        print([ (x['time'],x['k']) for x in st])
save('dresden-itinerary.json',I,1)
