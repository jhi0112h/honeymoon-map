import json
f='budapest.json'; s=open(f,encoding='utf-8').read(); P=json.loads(s)
assert json.dumps(P,ensure_ascii=False,indent=0)+'\n'==s
n=len(P); P=[p for p in P if p['k']!='b-parisi']; assert len(P)==n-1
for p in P:
    if p['k']=='b-mcd': p['t']='12/18 점심 · 바치 거리 바로 옆 맥도날드'
open(f,'w',encoding='utf-8').write(json.dumps(P,ensure_ascii=False,indent=0)+'\n'); print('ok')
