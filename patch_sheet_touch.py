# 모바일: 장소 카드가 열려 있을 때 시트 영역을 건드려도 시트가 저절로 펼쳐지지 않게 하고,
# 카드를 탭하면 시트를 최소로 내려 카드를 다시 크게 보여 준다. 핸들은 끌 때만 크기를 바꾼다.
REPL=[
 # 핸들: 카드가 열려 있을 때는 짧은 탭으로 단계 전환하지 않음(실수로 건드려 카드가 줄어드는 것 방지)
 ("    if(moved<6){ set(order[(order.indexOf(state)+1)%3]); return; }",
  "    if(moved<6){ if(!card.hidden){ set('peek'); return; } set(order[(order.indexOf(state)+1)%3]); return; }"),
 # 시트 영역 터치로 펼치기: 카드가 열려 있거나 핸들 근처(상단 40px)를 잡았을 때는 작동 안 함
 ("  side.addEventListener('pointerdown',e=>{ touching=true; if(!mq.matches||e.target.closest('.grab')||state==='full') return;",
  "  const nearGrab=e=>e.clientY-side.getBoundingClientRect().top<40;\n"
  "  side.addEventListener('pointerdown',e=>{ touching=!nearGrab(e)&&card.hidden; if(!mq.matches||e.target.closest('.grab')||nearGrab(e)||!card.hidden||state==='full') return;"),
 ("  side.addEventListener('touchstart',()=>{touching=true;},{passive:true});",
  "  side.addEventListener('touchstart',e=>{touching=card.hidden&&!(e.touches[0]&&e.touches[0].clientY-side.getBoundingClientRect().top<40);},{passive:true});"),
 ("  listEl.addEventListener('scroll',()=>{ if(touching&&mq.matches&&state!=='full') set('full'); },{passive:true});",
  "  listEl.addEventListener('scroll',()=>{ if(touching&&card.hidden&&mq.matches&&state!=='full') set('full'); },{passive:true});\n"
  "  // 장소 카드를 탭하면 시트를 최소로 내려 카드를 크게\n"
  "  card.addEventListener('pointerdown',e=>{ if(!mq.matches||state==='peek'||e.target.closest('.x')) return; set('peek'); },{passive:true});"),
]
CSS=[(".grab{display:flex;justify-content:center;align-items:center;width:100%;height:26px;",
      ".grab{display:flex;justify-content:center;align-items:center;width:100%;height:34px;")]
for f,reps in (('script.js',REPL),('gmap.js',REPL),('template.html',CSS),('gmap-template.html',CSS)):
    s=open(f,encoding='utf-8').read()
    for a,b in reps:
        assert s.count(a)==1,(f,a[:60]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
print('ok')
