# 12/12 프라하: 페트르진 푸니쿨라 빼고 트램 22번으로 포호르젤레츠(언덕 위)까지 직행
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/12':
        st=d['stops']; assert st[0]['k']=='hotel' and st[1]['k']=='petrin' and st[2]['k']=='loreta'
        st[0]['time']='09:00'; st[0]['note']='출발 · 트램 22번 (I. P. Pavlova) → 포호르젤레츠(Pohořelec) 하차, 갈아타기 없이 약 25~30분 · 언덕 위 정류장이라 오르막 없음'
        del st[1]
        st[1]['time']='09:35'; st[1]['note']='포호르젤레츠 정류장에서 도보 약 5분 · 10시 정각 종 연주'
        print([(x['time'],x['k']) for x in st[:4]])
save('itinerary.json',I,1)
