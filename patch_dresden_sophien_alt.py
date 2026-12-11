# 12/11 드레스덴 점심: 조피엔켈러를 대안(opt)으로 표시
import json
def load(f):
    s=open(f,encoding='utf-8').read(); return s,json.loads(s)
def save(f,d,ind): open(f,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=ind)+'\n')
s,I=load('dresden-itinerary.json'); assert json.dumps(I,ensure_ascii=False,indent=1)+'\n'==s
for d in I:
    if d['d']=='12/11':
        st=d['stops']; ks=[x['k'] for x in st]
        assert 'dd-sophien' not in ks
        j=ks.index('dd-gaense')
        st[j]['note']=st[j]['note'].replace('줄 길면 대안 (근처): ','줄 길면 대안: 조피엔켈러 (아래) · ')
        st.insert(j+1,{"time":"13:15","k":"dd-sophien","note":"점심 대안 · 츠빙거 옆 타셴베르크팔레 지하 중세 콘셉트 레스토랑 · 작센 요리, 한국인 후기 많음","opt":True})
save('dresden-itinerary.json',I,1)
print('ok')
