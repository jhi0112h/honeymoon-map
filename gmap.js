const CITIES = __CITIES__;
const CATS = {
  hotel:{label:"숙소·역", v:"--hotel"},
  xmas:{label:"크리스마스 마켓", v:"--xmas"},
  sight:{label:"명소", v:"--sight"},
  food:{label:"식당", v:"--food"},
  cafe:{label:"카페", v:"--cafe"},
  night:{label:"야경·바", v:"--night"}
};
let C, PLACES, PLAN, BYK;
const P=(lat,lng)=>[lng,lat]; // kept for shared list code
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const cssVar=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim()||'#555';
let mode='plan', day=0;
const active=new Set(Object.keys(CATS));
let query='', selected=null;
// ---------- 일정 편집 (이 브라우저에만 저장) ----------
let EDITS={}, editing=false, pickDay=null;
const editKey=()=>'planEdit:'+window.curCity;
function loadEdits(){ try{EDITS=JSON.parse(localStorage.getItem(editKey())||'{}')||{};}catch(e){EDITS={};} }
function saveEdits(){ const v=JSON.stringify(EDITS); try{localStorage.setItem(editKey(),v);}catch(e){alertBox('이 브라우저에는 저장할 수 없어요. 새로고침하면 바뀐 내용이 사라져요.');} if(window.syncPush) syncPush(editKey(),Object.keys(EDITS).length?v:null); }
const isEdited=i=>!!EDITS[PLAN[i].d];
function dayStops(i){ const e=EDITS[PLAN[i].d]; return (e||PLAN[i].stops).map(s=>({...s})); }
const actStops=i=>dayStops(i??day).filter(s=>!s.off);
function setDayStops(i,arr){ EDITS[PLAN[i].d]=arr; saveEdits(); }
function resetDay(i){ delete EDITS[PLAN[i].d]; saveEdits(); }
// 장소를 날짜 i에 추가하거나 꺼져 있으면 다시 켜기. 반환: 'on' | 'added' | 'already'
function addToDay(i,k,time){
  const arr=dayStops(i); const ex=arr.find(s=>s.k===k&&s.off);
  if(ex){ ex.off=false; if(time) ex.time=time; setDayStops(i,arr); return 'on'; }
  if(arr.some(s=>s.k===k&&!s.off)&&BYK[k].c!=='hotel') return 'already';
  const st={time:time||'',k,note:'',added:true};
  let at=-1;
  if(time) at=arr.findIndex(s=>!s.off&&/^\d/.test(s.time)&&s.time.padStart(5,'0')>time);
  if(at<0){ at=arr.length; const last=arr[arr.length-1]; if(!time&&last&&BYK[last.k]&&BYK[last.k].c==='hotel') at=arr.length-1; }
  arr.splice(at,0,st); setDayStops(i,arr); return 'added';
}
const dayKeys=()=>new Set((editing?dayStops(day):actStops(day)).map(s=>s.k));
function visible(p){
  if(mode==='plan') return dayKeys().has(p.k);
  if(mode==='book') return (window.bookKeys?window.bookKeys():new Set()).has(p.k);
  if(!active.has(p.c))return false;
  if(!query)return true;
  return (p.n+' '+p.en+' '+p.t+' '+(p.tip||'')+' '+p.a+' '+(p.m||'')+' '+CATS[p.c].label).toLowerCase().includes(query);
}

// ---------- Google Maps ----------
let gmap=null, routeLine=null, walkRenderers=[], ready=false;
const KEY_STORE='gmapsKey';
function getKey(){ if(window.GMAPS_KEY) return window.GMAPS_KEY; try{return localStorage.getItem(KEY_STORE)||'';}catch(e){return '';} }
function showSetup(msg){
  const s=document.getElementById('setup'); s.hidden=false;
  if(msg) document.getElementById('setupMsg').textContent=msg;
}
document.getElementById('keySave').onclick=()=>{
  const v=document.getElementById('keyInput').value.trim(); if(!v)return;
  try{localStorage.setItem(KEY_STORE,v);}catch(e){}
  location.reload();
};
document.getElementById('keyReset').onclick=()=>{try{localStorage.removeItem(KEY_STORE);}catch(e){} location.reload();};
window.gm_authFailure=()=>showSetup('API 키 인증에 실패했어요. 키가 맞는지, Maps JavaScript API가 사용 설정됐는지, 웹사이트 제한에 http://localhost:8000/* 이 들어 있는지 확인해 주세요.');
function loadMaps(){
  const k=getKey(); if(!k){showSetup();return;}
  const s=document.createElement('script');
  s.src=`https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(k)}&callback=initMap&language=ko&region=KR&v=weekly`;
  s.async=true; s.onerror=()=>showSetup('구글 지도 스크립트를 불러오지 못했어요. 인터넷 연결을 확인해 주세요.');
  document.head.appendChild(s);
}
window.initMap=function(){
  gmap=new google.maps.Map(document.getElementById('gmap'),{center:{lat:50.087,lng:14.42},zoom:14,mapTypeControl:false,streetViewControl:true,fullscreenControl:true,zoomControlOptions:{position:google.maps.ControlPosition.RIGHT_TOP},streetViewControlOptions:{position:google.maps.ControlPosition.RIGHT_TOP},fullscreenControlOptions:{position:google.maps.ControlPosition.TOP_RIGHT},clickableIcons:true,gestureHandling:'greedy'});
  gmap.addListener('click',()=>{selected=null;card.hidden=true;markList();render();});
  ready=true;
  setCity(window.curCity||startCity);
};
function drawBase(){ /* Google basemap handles geography */ }
function makePins(){
  Object.values(CITIES).forEach(c=>c.places.forEach(p=>{ if(p.marker){p.marker.setMap(null);p.marker=null;} }));
  if(!ready) return;
  PLACES.forEach(p=>{
    p.marker=new google.maps.Marker({position:{lat:p.lat,lng:p.lng},map:gmap,title:p.n});
    p.marker.addListener('click',()=>select(p.id,false));
  });
}
function drawRoute(){
  if(routeLine){routeLine.setMap(null);routeLine=null;}
  clearWalk();
  if(!ready||mode!=='plan')return;
  const pts=actStops(day).map(s=>BYK[s.k]).filter(Boolean).map(p=>({lat:p.lat,lng:p.lng}));
  routeLine=new google.maps.Polyline({path:pts,map:gmap,strokeOpacity:0,icons:[{icon:{path:'M 0,-1 0,1',strokeOpacity:.9,strokeColor:PLAN[day].color,scale:3},offset:'0',repeat:'14px'}]});
}
function clearWalk(){ walkRenderers.forEach(r=>r.setMap(null)); walkRenderers=[]; const b=document.getElementById('walkBtn'); if(b) b.setAttribute('aria-pressed','false'); }
async function showWalk(){
  if(!ready||mode!=='plan')return;
  if(walkRenderers.length){clearWalk(); if(routeLine)routeLine.setMap(gmap); return;}
  const pts=[]; actStops(day).forEach(s=>{const p=BYK[s.k]; if(p && !(pts.length&&pts[pts.length-1].k===p.k)) pts.push(p);});
  if(pts.length<2)return;
  const svc=new google.maps.DirectionsService();
  const chunks=[]; for(let i=0;i<pts.length-1;i+=24) chunks.push(pts.slice(i,Math.min(i+25,pts.length)));
  const btn=document.getElementById('walkBtn'); btn.setAttribute('aria-pressed','true');
  for(const ch of chunks){
    try{
      const res=await svc.route({origin:{lat:ch[0].lat,lng:ch[0].lng},destination:{lat:ch.at(-1).lat,lng:ch.at(-1).lng},waypoints:ch.slice(1,-1).map(p=>({location:{lat:p.lat,lng:p.lng},stopover:true})),travelMode:google.maps.TravelMode.WALKING});
      const r=new google.maps.DirectionsRenderer({map:gmap,directions:res,suppressMarkers:true,preserveViewport:true,polylineOptions:{strokeColor:PLAN[day].color,strokeWeight:5,strokeOpacity:.85}});
      walkRenderers.push(r);
    }catch(e){ alertBox('도보 경로를 불러오지 못했어요. Directions API가 사용 설정돼 있는지 확인해 주세요.'); break; }
  }
  if(routeLine&&walkRenderers.length) routeLine.setMap(null);
}
function alertBox(t){const n=document.getElementById('notice'); n.textContent=t; n.hidden=false; setTimeout(()=>n.hidden=true,6000);}
function render(){
  if(!ready)return;
  const order={}; if(mode==='plan'){actStops(day).forEach((s,i)=>{(order[s.k]=order[s.k]||[]).push(i+1);});}
  PLACES.forEach((p,i)=>{
    if(!p.marker)return;
    const v=visible(p); p.marker.setVisible(v); if(!v)return;
    const sel=selected===i, numbered=mode==='plan'&&order[p.k];
    const color=numbered?(p.c==='hotel'?cssVar('--hotel'):PLAN[day].color):cssVar(CATS[p.c].v);
    p.marker.setIcon({path:google.maps.SymbolPath.CIRCLE,scale:numbered?11:(sel?9:7),fillColor:color,fillOpacity:(mode==='plan'&&!numbered)?.4:1,strokeColor:sel?'#111':'#fff',strokeWeight:sel?3:2,labelOrigin:new google.maps.Point(0,0)});
    p.marker.setLabel(numbered?{text:p.c==='hotel'?'H':String(order[p.k][0]),color:'#fff',fontSize:'11px',fontWeight:'700'}:null);
    p.marker.setZIndex(sel?1000:(numbered?500:100));
  });
}
function fitTo(list){
  if(!ready||!list.length)return;
  if(list.length===1){gmap.setCenter({lat:list[0].lat,lng:list[0].lng});gmap.setZoom(16);const sb=(window.sheetHeight?window.sheetHeight():0); if(sb) gmap.panBy(0,sb/2); render();return;}
  const b=new google.maps.LatLngBounds(); list.forEach(p=>b.extend({lat:p.lat,lng:p.lng}));
  const sb=(window.sheetHeight?window.sheetHeight():0); gmap.fitBounds(b,{top:50,right:50,bottom:Math.max(40,sb+30),left:30}); render();
}
document.getElementById('zall').onclick=()=>fitTo(PLACES.filter(visible));
document.getElementById('walkBtn').onclick=()=>showWalk();

// transit directions between stops (Google Directions, TRANSIT mode)
const VEH={SUBWAY:'지하철',METRO_RAIL:'지하철',TRAM:'트램',BUS:'버스',INTERCITY_BUS:'시외버스',HEAVY_RAIL:'기차',COMMUTER_TRAIN:'교외열차',HIGH_SPEED_TRAIN:'고속열차',RAIL:'열차',FUNICULAR:'푸니쿨라',FERRY:'페리',CABLE_CAR:'케이블카',TROLLEYBUS:'트롤리버스',MONORAIL:'모노레일',SHARE_TAXI:'합승택시',OTHER:'교통'};
const tCache={};
window.showTransit=function(a,b,d,time,box,btn){
  if(!ready){ box.hidden=false; box.textContent='구글 지도가 로드된 뒤에 사용할 수 있어요.'; return; }
  if(!box.hidden && box.dataset.loaded){ box.hidden=true; return; }
  box.hidden=false; box.textContent='경로를 찾는 중...';
  const key=a.k+'>'+b.k+'@'+d+time;
  const show=html=>{ box.innerHTML=html; box.dataset.loaded='1'; };
  if(tCache[key]) return show(tCache[key]);
  const req={origin:{lat:a.lat,lng:a.lng},destination:{lat:b.lat,lng:b.lng},travelMode:google.maps.TravelMode.TRANSIT};
  const m=/^(\d{1,2}):(\d{2})$/.exec(time||''); const dm=/^(\d{1,2})\/(\d{1,2})$/.exec(d||'');
  if(m&&dm){ req.transitOptions={arrivalTime:new Date(Date.UTC(2026,+dm[1]-1,+dm[2],+m[1]-1,+m[2]))}; }
  new google.maps.DirectionsService().route(req).then(res=>{
    const leg=res.routes[0].legs[0];
    const steps=leg.steps.map(st=>{
      if(st.travel_mode==='TRANSIT'&&st.transit){ const t=st.transit, ln=t.line||{}; const v=VEH[(ln.vehicle||{}).type]||'교통';
        return `<li><b>${v} ${esc(ln.short_name||ln.name||'')}</b> ${t.headsign?esc(t.headsign)+' 방향':''}<br>${esc(t.departure_stop.name)} → ${esc(t.arrival_stop.name)} · ${t.num_stops}정거장 · ${esc(st.duration.text)}${t.departure_time?` · ${esc(t.departure_time.text)} 출발`:''}</li>`; }
      return `<li>도보 ${esc(st.duration.text)} <span class="muted">(${esc(st.distance.text)})</span></li>`; }).join('');
    const html=`<div class="tsum">총 ${esc(leg.duration.text)}${leg.departure_time?` · ${esc(leg.departure_time.text)} 출발 → ${esc(leg.arrival_time.text)} 도착`:''}</div><ol>${steps}</ol><div class="muted">구글 대중교통 경로 기준 · 현지 시간 · 짐이 많거나 늦은 밤이면 택시·우버도 고려</div>`;
    tCache[key]=html; show(html);
  }).catch(()=>{ show(`대중교통 경로를 찾지 못했어요. 택시·우버나 구글 지도 앱 길찾기를 이용하세요.`); });
};
// my location (GPS)
let myMarker=null, myCircle=null, myWatch=null, myFirst=true;
function myLocToggle(){
  const b=document.getElementById('myLocBtn');
  if(!navigator.geolocation){alert('이 브라우저는 위치 기능을 지원하지 않아요.');return;}
  if(myWatch!==null && myMarker){ gmap.panTo(myMarker.getPosition()); if(gmap.getZoom()<16) gmap.setZoom(16); return; }
  b.setAttribute('aria-pressed','true'); myFirst=true;
  myWatch=navigator.geolocation.watchPosition(pos=>{
    if(!ready) return;
    const ll={lat:pos.coords.latitude,lng:pos.coords.longitude};
    if(!myMarker){
      myCircle=new google.maps.Circle({map:gmap,center:ll,radius:pos.coords.accuracy,strokeColor:'#1a73e8',strokeOpacity:.3,strokeWeight:1,fillColor:'#1a73e8',fillOpacity:.12,clickable:false});
      myMarker=new google.maps.Marker({map:gmap,position:ll,title:'내 위치',zIndex:9999,icon:{path:google.maps.SymbolPath.CIRCLE,scale:8,fillColor:'#1a73e8',fillOpacity:1,strokeColor:'#fff',strokeWeight:3}});
    } else { myMarker.setPosition(ll); myCircle.setCenter(ll); myCircle.setRadius(pos.coords.accuracy); }
    if(myFirst){ myFirst=false; gmap.panTo(ll); if(gmap.getZoom()<16) gmap.setZoom(16); }
  },err=>{
    b.setAttribute('aria-pressed','false'); if(myWatch!==null) navigator.geolocation.clearWatch(myWatch); myWatch=null;
    alert(err.code===1?'위치 권한이 꺼져 있어요. 브라우저/휴대폰 설정에서 이 사이트의 위치 접근을 허용해 주세요.':'현재 위치를 찾지 못했어요. 잠시 후 다시 눌러 주세요.');
  },{enableHighAccuracy:true,maximumAge:5000,timeout:20000});
}
document.addEventListener('click',e=>{ if(e.target.closest&&e.target.closest('#myLocBtn')) myLocToggle(); });

// links & card
// 장소별 메모 (이 기기 저장 + 공유 연결 시 DB 동기화)
const memoKey=p=>'memo:'+window.curCity+':'+p.k;
function getMemo(p){ try{return localStorage.getItem(memoKey(p))||'';}catch(e){return '';} }
function setMemo(p,v){ if(v===getMemo(p)) return true; try{ v.trim()?localStorage.setItem(memoKey(p),v):localStorage.removeItem(memoKey(p)); }catch(e){ return false; } if(window.syncPush) syncPush(memoKey(p),v.trim()?v:null); return true; }
const memoLine=p=>{ const m=getMemo(p); return m?`<div class="memol">메모 · ${esc(m)}</div>`:''; };
function memoHtml(p){ return `<div class="memo"><b>내 메모</b><textarea rows="3" placeholder="예: 창가 자리 요청, 현금만 가능, 꼭 먹어볼 것…" aria-label="내 메모">${esc(getMemo(p))}</textarea><div class="mmsg">입력하면 자동 저장 · ${window.whereSaved?whereSaved():'이 기기에 저장돼요'}</div></div>`; }
function wireMemo(p){
  const box=card.querySelector('.memo'); if(!box) return;
  const ta=box.querySelector('textarea'), msg=box.querySelector('.mmsg'); let tmr=null;
  const save=()=>{ const ok=setMemo(p,ta.value); msg.textContent=ok?'저장했어요 · '+(window.whereSaved?whereSaved():'이 기기에 저장돼요'):'이 브라우저에는 저장할 수 없어요'; if(mode!=='book'){ const sc=listEl.scrollTop; build(); listEl.scrollTop=sc; } };
  ta.addEventListener('input',()=>{ msg.textContent='입력 중…'; clearTimeout(tmr); tmr=setTimeout(save,600); });
  ta.addEventListener('blur',()=>{ clearTimeout(tmr); save(); });
}

// 장소 카드에서 일정에 넣기 / 다시 켜기
function planAddHtml(p){
  const opts=PLAN.map((D,i)=>{ const ss=dayStops(i); const on=ss.some(s=>s.k===p.k&&!s.off), off=!on&&ss.some(s=>s.k===p.k);
    return `<option value="${i}" ${i===(pickDay??day)?'selected':''}>${D.d} (${D.w})${on?' · 들어있음':off?' · 꺼짐':''}</option>`; }).join('');
  return `<div class="padd"><b>일정에 넣기</b><div class="prow"><select aria-label="날짜">${opts}</select><input type="time" aria-label="시간 (선택)"><button class="ebtn on">추가</button></div><div class="pmsg"></div></div>`;
}
function wirePlanAdd(p){
  const box=card.querySelector('.padd'); if(!box) return;
  const sel=box.querySelector('select'), btn=box.querySelector('button'), msg=box.querySelector('.pmsg'), tm=box.querySelector('input');
  const upd=()=>{ const i=+sel.value, ss=dayStops(i); const on=ss.some(s=>s.k===p.k&&!s.off), off=!on&&ss.some(s=>s.k===p.k);
    btn.textContent=off?'다시 켜기':'추가'; btn.disabled=on&&p.c!=='hotel';
    msg.textContent=on?(p.c==='hotel'?'이미 들어있어요. 한 번 더 넣을 수 있어요.':'이 날 일정에 이미 들어있어요.'):off?'이 날 꺼 둔 장소예요. 누르면 다시 동선에 들어가요.':'시간을 넣으면 그 시간 순서에, 비우면 일정 끝(숙소 앞)에 들어가요.'; };
  sel.onchange=upd; upd();
  btn.onclick=()=>{ const i=+sel.value, r=addToDay(i,p.k,tm.value);
    alertBox(r==='on'?`${PLAN[i].d} 일정에서 ${p.n}을(를) 다시 켰어요`:r==='added'?`${PLAN[i].d} 일정에 ${p.n}을(를) 추가했어요`:'이미 들어있어요');
    const keep=selected; build(); render(); if(mode==='plan') buildDayMarks(); if(keep!=null) select(keep,false); };
}
const q=s=>encodeURIComponent(s);
const menuHtml=p=>p.menu?`<div class="menu"><b>추천 메뉴</b><ol>${p.menu.map((m,i)=>`<li>${esc(m)}${p.menuo&&p.menuo[i]?`<span class="mo">${esc(p.menuo[i])}</span>`:''}</li>`).join('')}</ol></div>`:'';
const PRICE={'$':'€ 저렴','$$ - $$$':'€€ 보통','$$$$':'€€€ 고급'};
function revHtml(p){const v=p.rev; if(!v)return '';
  const row=(lab,x)=>x==null?'':`<div class="sr"><span>${lab}</span><span class="bar"><i style="width:${(x/5*100).toFixed(0)}%"></i></span><b>${x.toFixed(1)}</b></div>`;
  return `<div class="rev"><div class="rh"><b>리뷰 점수</b><span>★ ${v.r.toFixed(1)} · 리뷰 ${v.c.toLocaleString()}개${v.p?' · '+(PRICE[v.p]||v.p):''}</span></div>
    ${row('맛',v.F)}${row('분위기',v.A)}${row('서비스',v.S)}${row('가성비',v.V)}
    ${v.ko?`<p class="rs">${esc(v.ko)}</p>`:''}<div class="credit">트립어드바이저 세부 평점 · 요약은 트립어드바이저 AI 리뷰 요약을 한국어로 정리</div></div>`;}
const revLine=p=>p.rev?`<div class="rl">★${p.rev.r.toFixed(1)} (${p.rev.c.toLocaleString()}) · 맛 ${p.rev.F??'-'} · 분위기 ${p.rev.A??'-'} · 서비스 ${p.rev.S??'-'} · 가성비 ${p.rev.V??'-'}</div>`:'';
function guideHtml(p){const g=p.guide; if(!g)return '';
  const sec=(lab,arr)=>arr&&arr.length?`<div class="gs"><b>${lab}</b><ul>${arr.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>`:'';
  return `<details class="guide" open><summary>상세 가이드</summary>
    ${g.d?`<div class="gs"><b>소요 시간</b><p>${esc(g.d)}</p></div>`:''}
    ${sec('무료 · 유료 구분',g.fr)}${sec('티켓 · 예약 · 운영',g.tk)}${sec('추천 관람 순서',g.rt)}${sec('꼭 볼 것',g.see)}${sec('포토 스팟',g.ph)}${sec('주의 · 겨울 팁',g.wn)}
  </details>`;}
const menuLine=p=>p.menu?`<div class="mn">추천 · ${p.menu.map(esc).join(' · ')}</div>`:'';
function links(p){
  const src=(p.links||[]).map(l=>`<a href="${esc(l.u)}" target="_blank" rel="noopener">${esc(l.t)} ↗</a>`).join('');
  const nav=`<a href="https://www.google.com/maps/search/?api=1&query=${q(p.en+' '+C.en)}" target="_blank" rel="noopener">구글 지도에서 길찾기 ↗</a>`;
  return `${p.note?`<div class="tip"><b>출처 확인</b> ${esc(p.note)}</div>`:''}
    <div class="meta">참조 링크</div><div class="links">${src||'<span class="meta">확인된 출처 없음</span>'}</div>
    <div class="links">${nav}</div>`;
}
const thumb=p=>p.img?`<img class="thumb" src="${p.img}" alt="" loading="lazy">`:`<div class="thumb ph">사진<br>링크</div>`;
const card=document.getElementById('card');
const listEl=document.getElementById('list');
function select(i,fromList){
  selected=i; const p=PLACES[i];
  card.hidden=false;
  card.innerHTML=`<button class="x" aria-label="닫기">×</button>
    ${p.img?`<img src="${p.img}" alt="${esc(p.n)}"><div class="credit">사진: Wikimedia Commons (위키백과 대표 이미지)</div>`:''}
    <h2><span style="width:10px;height:10px;border-radius:50%;background:var(${CATS[p.c].v});display:inline-block"></span>${esc(p.n)}${p.m?`<span class="meal">${p.m}</span>`:''}</h2>
    <div class="meta">${esc(p.en)} · ${esc(p.a)} · ${CATS[p.c].label}</div>
    <p>${esc(p.t)}</p>${(p.k==='p-disney'||p.k==='p-daw'||p.k==='p-remy')?'<button class="dbtn" onclick="openDisney()">디즈니 상세 일정 보기</button>':''}
    ${guideHtml(p)}
    ${revHtml(p)}
    ${menuHtml(p)}
    ${p.tip?`<div class="tip"><b>팁</b> ${esc(p.tip)}</div>`:''}
    ${memoHtml(p)}
    ${planAddHtml(p)}
    ${links(p)}`;
  wirePlanAdd(p); wireMemo(p);
  card.querySelector('.x').onclick=()=>{selected=null;card.hidden=true;markList();render();};
  if(fromList&&ready){gmap.panTo({lat:p.lat,lng:p.lng}); if(gmap.getZoom()<15) gmap.setZoom(16); const ch=matchMedia('(max-width:760px)').matches?card.getBoundingClientRect().height:0; if(ch) setTimeout(()=>gmap.panBy(0,ch/2),50);}
  markList(!fromList); render();
}
function markList(scroll){
  listEl.querySelectorAll('[data-id]').forEach(it=>{
    const s=+it.dataset.id===selected; it.classList.toggle('sel',s);
    if(s&&scroll)it.scrollIntoView({block:'nearest'});
  });
}
function row(p){
  const it=document.createElement('div'); it.tabIndex=0; it.dataset.id=p.id;
  it.onclick=()=>select(p.id,true); it.onkeydown=e=>{if(e.key==='Enter')select(p.id,true);};
  return it;
}

const hav=(a,b)=>{const R=6371,t=x=>x*Math.PI/180;const dl=t(b.lat-a.lat),dn=t(b.lng-a.lng);const h=Math.sin(dl/2)**2+Math.cos(t(a.lat))*Math.cos(t(b.lat))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(h));};
function segHtml(a,b){
  if(!a||!b||a.k===b.k) return '';
  const km=hav(a,b), walkMin=Math.round(km*1.3/4.8*60);
  const gurl=`https://www.google.com/maps/dir/?api=1&origin=${a.lat},${a.lng}&destination=${b.lat},${b.lng}&travelmode=`;
  if(km<0.9) return `<div class="seg walk">↓ 도보 약 ${Math.max(1,walkMin)}분 <a href="${gurl}walking" target="_blank" rel="noopener">길찾기 ↗</a></div>`;
  return `<div class="seg ride"><span>↓ 약 ${km.toFixed(1)}km · 교통편 필요 (도보면 약 ${walkMin}분)</span>
    <span class="segbtns">${window.showTransit?`<button class="tbtn" data-from="${a.k}" data-to="${b.k}">추천 이동 방법</button>`:''}<a href="${gurl}transit" target="_blank" rel="noopener">구글 지도 대중교통 ↗</a></span>
    <div class="tres" hidden></div></div>`;
}
const prevStop=k=>BYK[k];
// 손잡이(⠿)를 끌어서 순서 바꾸기 — 마우스·터치 모두 (pointer events)
function enableDrag(commit){
  const rows=()=>[...listEl.querySelectorAll('.stop.editing')];
  listEl.querySelectorAll('.stop.editing .hdl').forEach(h=>{
    h.addEventListener('click',e=>e.stopPropagation());
    h.addEventListener('pointerdown',e=>{
      if(e.button>0) return;
      e.preventDefault(); e.stopPropagation();
      const it=h.closest('.stop'); if(h.setPointerCapture) try{h.setPointerCapture(e.pointerId);}catch(_){}
      const r0=it.getBoundingClientRect(), off=e.clientY-r0.top;
      const ph=document.createElement('div'); ph.className='dph'; ph.style.height=r0.height+'px'; it.after(ph);
      Object.assign(it.style,{position:'fixed',left:r0.left+'px',top:r0.top+'px',width:r0.width+'px',zIndex:60});
      it.classList.add('drag'); listEl.classList.add('dnd');
      let lastY=e.clientY;
      const place=y=>{ it.style.top=(y-off)+'px';
        const others=rows().filter(x=>x!==it); let target=null;
        for(const o of others){ const b=o.getBoundingClientRect(); if(y<b.top+b.height/2){target=o;break;} }
        if(target){ if(ph.nextElementSibling!==target) target.before(ph); } else if(others.length) others[others.length-1].after(ph); };
      const timer=setInterval(()=>{ const b=listEl.getBoundingClientRect(); const d=lastY<b.top+48?-14:lastY>b.bottom-48?14:0; if(d){ listEl.scrollTop+=d; place(lastY);} },30);
      const move=ev=>{ lastY=ev.clientY; place(ev.clientY); };
      const up=()=>{
        clearInterval(timer); h.removeEventListener('pointermove',move); h.removeEventListener('pointerup',up); h.removeEventListener('pointercancel',up);
        ph.replaceWith(it); it.removeAttribute('style'); it.classList.remove('drag'); listEl.classList.remove('dnd');
        const order=rows().map(x=>+x.dataset.idx);
        if(order.some((v,i)=>v!==i)){ const arr=dayStops(day); commit(order.map(i=>arr[i])); }
      };
      h.addEventListener('pointermove',move); h.addEventListener('pointerup',up); h.addEventListener('pointercancel',up);
    });
  });
}
function refreshPlan(){ build(); render(); buildDayMarks(); }
function buildDayMarks(){ planCtl.querySelectorAll('.day').forEach((b,i)=>{ const bb=b.querySelector('b'); const has=bb.querySelector('.edm'); if(isEdited(i)&&!has) bb.insertAdjacentHTML('beforeend','<i class="edm" title="수정한 날"></i>'); if(!isEdited(i)&&has) has.remove(); }); }
function buildPlan(){
  listEl.innerHTML='';
  const D=PLAN[day], all=dayStops(day), edited=isEdited(day);
  const h=document.createElement('div');h.className='dayhead';
  h.innerHTML=`<h3>${D.d} (${D.w}) ${esc(D.title)}</h3>${all.some(x=>x.k==='p-disney'&&!x.off)?'<button class="dbtn" onclick="openDisney()">디즈니 상세 일정 보기</button>':''}<p>번호는 방문 순서, 지도 선은 직선 연결이에요. <b>선택</b> 표시는 시간이 빠듯하면 빼도 되는 곳이에요. ${esc(C.planNote)}</p>
    <div class="edbar">${editing
      ?`<button class="ebtn on" data-a="done">편집 완료</button><button class="ebtn" data-a="pick">＋ 장소에서 추가</button>${edited?'<button class="ebtn warn" data-a="reset">원래 일정으로</button>':''}`
      :`<button class="ebtn" data-a="edit">일정 편집</button>${edited?'<span class="edtag">이 날은 수정한 일정이에요 ('+(window.shared&&shared()?'공유 중':'이 기기에만 저장')+')</span>':''}`}</div>
    ${editing?'<p class="edhelp">오른쪽 ⠿ 손잡이를 끌어서 순서를 바꾸고, 끄기를 누르면 동선과 번호에서 빠져요. 시간과 메모도 고칠 수 있어요. '+(window.whereSaved?esc(whereSaved()):'')+'</p>':''}`;
  h.querySelectorAll('.ebtn').forEach(bt=>bt.onclick=()=>{
    const a=bt.dataset.a;
    if(a==='edit'){editing=true;refreshPlan();}
    else if(a==='done'){editing=false;refreshPlan();}
    else if(a==='pick'){pickDay=day;editing=false;setMode('all');}
    else if(a==='reset'){ if(bt.dataset.sure){resetDay(day);refreshPlan();} else {bt.dataset.sure='1';bt.textContent='한 번 더 누르면 되돌려요';setTimeout(()=>{if(bt.isConnected){delete bt.dataset.sure;bt.textContent='원래 일정으로';}},3000);} }
  });
  listEl.appendChild(h);
  const commit=arr=>{setDayStops(day,arr);refreshPlan();};
  let prevP=null, no=0, offN=0;
  all.forEach((s,idx)=>{
    const p=BYK[s.k]; if(!p)return;
    if(s.off&&!editing){offN++;return;}
    if(!s.off){
      if(prevP){ const sg=document.createElement('div'); sg.innerHTML=segHtml(prevP,p); const el=sg.firstElementChild; if(el){ listEl.appendChild(el); const bt=el.querySelector('.tbtn'); if(bt) bt.onclick=ev=>{ev.stopPropagation(); window.showTransit(prevStop(bt.dataset.from),p,D.d,s.time,el.querySelector('.tres'),bt);}; } }
      prevP=p; no++;
    }
    const it=row(p); it.className='stop'+(s.opt?' opt':'')+(s.off?' off':'')+(editing?' editing':'');
    const badge=s.off?'<span class="no offn">–</span>':`<span class="no" style="background:${p.c==='hotel'?'var(--hotel)':D.color}">${p.c==='hotel'?'H':no}</span>`;
    const tm=editing?`<input class="etime" type="time" value="${esc(/^\d{1,2}:\d{2}$/.test(s.time)?s.time.padStart(5,'0'):'')}" aria-label="시간">`:`<span class="tm">${esc(s.time)}</span>`;
    const note=editing?`<input class="enote" type="text" value="${esc(s.note||'')}" placeholder="메모" aria-label="메모">`:`<div class="nt">${esc(s.note)}</div>`;
    it.innerHTML=`${tm}${badge}
      <div><div class="nm">${esc(p.n)}${s.opt?'<span class="ob">선택</span>':''}${s.added?'<span class="ab">추가</span>':''}${s.off?'<span class="ob">꺼짐</span>':''}${p.guide?'<span class="gb">가이드</span>':''}</div>${note}${editing?'':memoLine(p)+menuLine(p)+revLine(p)}
      ${editing?`<div class="ectl"><button data-a="off" class="${s.off?'on':''}">${s.off?'켜기':'끄기'}</button>${s.added?'<button data-a="del" class="warn">삭제</button>':''}</div>`:''}</div>${editing?'<span class="hdl" title="끌어서 순서 바꾸기" aria-label="끌어서 순서 바꾸기">⠿</span>':thumb(p)}`;
    it.dataset.idx=idx;
    if(editing){
      it.querySelectorAll('input,button').forEach(x=>{x.addEventListener('click',e=>e.stopPropagation()); x.addEventListener('keydown',e=>e.stopPropagation());});
      it.querySelector('.etime').addEventListener('change',e=>{const arr=dayStops(day); arr[idx].time=e.target.value; setDayStops(day,arr); buildDayMarks();});
      it.querySelector('.enote').addEventListener('change',e=>{const arr=dayStops(day); arr[idx].note=e.target.value; setDayStops(day,arr); buildDayMarks();});
      it.querySelectorAll('.ectl button').forEach(bt=>bt.onclick=()=>{
        const arr=dayStops(day), a=bt.dataset.a;
        if(a==='off') arr[idx].off=!arr[idx].off;
        else if(a==='del') arr.splice(idx,1);
        commit(arr);
      });
    }
    listEl.appendChild(it);
  });
  if(editing) enableDrag(commit);
  if(offN){ const o=document.createElement('div'); o.className='offsum'; o.innerHTML=`꺼 둔 장소 ${offN}곳 · <button class="ebtn">편집에서 다시 켜기</button>`; o.querySelector('button').onclick=()=>{editing=true;refreshPlan();}; listEl.appendChild(o); }
  listEl.appendChild(foot());
  markList();
}
function buildAll(){
  listEl.innerHTML=''; let shown=0;
  if(pickDay!=null){
    const D=PLAN[pickDay]; const bn=document.createElement('div'); bn.className='pickbar';
    bn.innerHTML=`<b>${D.d} (${D.w}) 일정에 추가할 장소를 고르세요</b><span>＋를 누르면 일정 끝(숙소 앞)에 들어가요. 꺼 둔 장소는 다시 켜져요.</span><button class="ebtn on">끝내고 일정 보기</button>`;
    bn.querySelector('button').onclick=()=>{day=pickDay;pickDay=null;editing=true;buildControls();setMode('plan');};
    listEl.appendChild(bn);
  }
  const order={hotel:0,xmas:1,sight:2,night:3,food:4,cafe:5};
  C.areas.forEach(a=>{
    const items=PLACES.filter(p=>p.a===a&&visible(p)); if(!items.length)return;
    const h=document.createElement('div');h.className='area';h.textContent=a+'  '+items.length;listEl.appendChild(h);
    items.sort((x,y)=>order[x.c]-order[y.c]).forEach(p=>{
      shown++; const it=row(p); it.className='item';
      it.innerHTML=`<span class="dot" style="background:var(${CATS[p.c].v})"></span>
        <div class="nm">${esc(p.n)}<span class="en">${esc(p.en)}</span>${p.m?`<span class="meal">${p.m}</span>`:''}</div>
        <div class="tp">${esc(p.t)}${memoLine(p)}${menuLine(p)}${revLine(p)}</div>${thumb(p)}`;
      if(pickDay!=null){
        const ss=dayStops(pickDay), on=ss.some(x=>x.k===p.k&&!x.off), off=!on&&ss.some(x=>x.k===p.k), lock=on&&p.c!=='hotel';
        const ab=document.createElement('button'); ab.className='addbtn'+(lock?' in':'');
        ab.textContent=lock?'✓ 일정에 있음':off?'＋ 다시 켜기':'＋ 추가'; ab.disabled=lock;
        ab.onclick=e=>{e.stopPropagation(); const r=addToDay(pickDay,p.k); alertBox(r==='on'?`${p.n}: 다시 켰어요`:r==='added'?`${p.n}: ${PLAN[pickDay].d} 일정에 추가했어요`:'이미 일정에 있어요'); build(); };
        it.appendChild(ab);
      }
      listEl.appendChild(it);
    });
  });
  if(!shown){const e=document.createElement('p');e.className='src';e.style.padding='18px';e.textContent='조건에 맞는 장소가 없어요. 검색어를 바꾸거나 위의 분류를 다시 켜 보세요.';listEl.appendChild(e);}
  listEl.appendChild(foot()); markList();
}
function foot(){
  const s=document.createElement('p');s.className='src';s.style.padding='14px 18px';
  s.textContent='지도는 위치 감을 잡기 위한 간략도이고 핀 좌표는 근사치예요. 사진은 위키백과에 대표 이미지가 있는 곳만 넣었고, 나머지는 카드의 참조 링크와 구글 지도에서 확인하세요. 영업시간·마켓 일정은 출발 전 다시 확인하세요.';
  return s;
}
function build(){mode==='plan'?buildPlan():mode==='book'?buildBook():buildAll(); drawRoute();}

// controls
// ---------- 공유 동기화 (Supabase) : 일정 편집·메모를 두 사람이 같이 보기 ----------
// URL과 anon(publishable) 키는 공개돼도 되는 값. 테이블은 RLS로 막혀 있고, 공유 코드를 아는 사람만 RPC로 읽고 쓸 수 있음.
const SB_URL='https://rpuchcsdpsoxuxghnweb.supabase.co', SB_KEY='sb_publishable_63pn2_JYkfxjFTZ-ynvY8w_N2G4xW_o';
const SYNC_RE=/^(planEdit|memo|res):/;
const shared=()=>!!(sbOn()&&tripCode());
const whereSaved=()=>shared()?'공유 DB에 저장돼요':'아직 이 기기에만 저장돼요 · 위의 [공유]로 연결하면 DB에 저장·공유돼요';
const sbOn=()=>!!(SB_URL&&SB_KEY);
const lsGet=(k,d)=>{ try{ const v=localStorage.getItem(k); return v==null?d:v; }catch(e){ return d; } };
const lsSet=(k,v)=>{ try{ v==null?localStorage.removeItem(k):localStorage.setItem(k,v); }catch(e){} };
const tripCode=()=>lsGet('tripCode','');
let syncState={st:'off',at:0,err:''};
async function rpc(fn,args){
  const r=await fetch(SB_URL.replace(/\/$/,'')+'/rest/v1/rpc/'+fn,{method:'POST',headers:{'Content-Type':'application/json',apikey:SB_KEY,Authorization:'Bearer '+SB_KEY},body:JSON.stringify(args)});
  const t=await r.text(); let j=null; try{ j=t?JSON.parse(t):null; }catch(e){}
  if(!r.ok) throw new Error((j&&(j.message||j.hint))||('HTTP '+r.status));
  return j;
}
const queue=()=>{ try{ return JSON.parse(lsGet('syncQueue','{}'))||{}; }catch(e){ return {}; } };
window.syncPush=function(key,val){
  if(!sbOn()||!tripCode()||!SYNC_RE.test(key)) return;
  const q=queue(); q[key]=val; lsSet('syncQueue',JSON.stringify(q)); flush();
};
let flushing=null;
async function flush(){
  if(flushing) return flushing;
  flushing=(async()=>{
    const q=queue(); const keys=Object.keys(q);
    for(const k of keys){
      await rpc('put_state',{p_code:tripCode(),p_key:k,p_value:q[k]});
      const q2=queue(); if(q2[k]===q[k]){ delete q2[k]; lsSet('syncQueue',JSON.stringify(q2)); }
    }
    setSync('ok');
  })().catch(e=>{ setSync('err',e.message); }).finally(()=>{ flushing=null; });
  return flushing;
}
async function syncPull(){
  if(!sbOn()||!tripCode()) return setSync('off');
  try{
    await flush(); if(Object.keys(queue()).length) return; // 아직 못 올린 변경이 있으면 덮어쓰지 않음
    const rows=await rpc('get_state',{p_code:tripCode()})||[];
    const srv={}; rows.forEach(r=>srv[r.key]=r.value);
    let changed=false;
    localKeys().forEach(k=>{ if(!(k in srv)){ lsSet(k,null); changed=true; } });
    Object.entries(srv).forEach(([k,v])=>{ if(lsGet(k,null)!==v){ lsSet(k,v); changed=true; } });
    setSync('ok');
    if(changed) applyRemote();
  }catch(e){ setSync('err',e.message); }
}
function applyRemote(){
  const ta=document.activeElement; if(ta&&(ta.tagName==='TEXTAREA'||ta.tagName==='INPUT')&&ta.type!=='search') return; // 입력 중이면 다음 동기화 때 반영
  loadEdits(); const keep=selected, sc=listEl.scrollTop; build(); render(); if(mode==='plan') buildDayMarks(); listEl.scrollTop=sc;
  if(keep!=null&&!card.hidden) select(keep,false);
}
function refreshAll(){ loadEdits(); const sc=listEl.scrollTop; build(); render(); if(mode==='plan'&&window.buildDayMarks) buildDayMarks(); listEl.scrollTop=sc; if(selected!=null&&!card.hidden) select(selected,false); }
function setSync(st,err){
  syncState={st,at:st==='ok'?Date.now():syncState.at,err:err||''};
  const bn=document.getElementById('syncBanner');
  if(bn){ bn.hidden=!(sbOn()&&!tripCode()); }
  const b=document.getElementById('syncBtn'); if(!b) return;
  b.dataset.st=st; b.textContent=st==='ok'?'공유 중':st==='err'?'공유 오류':'공유';
  b.title=st==='ok'?'마지막 동기화 '+new Date(syncState.at).toLocaleTimeString():st==='err'?syncState.err:'일정·메모·예약 체크 공유 설정';
}
function localKeys(){ const out=[]; try{ for(let i=0;i<localStorage.length;i++){ const k=localStorage.key(i); if(SYNC_RE.test(k)) out.push(k); } }catch(e){} return out; }
async function uploadAll(skip){
  const q=queue(); localKeys().forEach(k=>{ if(!skip||!skip.has(k)) q[k]=lsGet(k,null); }); lsSet('syncQueue',JSON.stringify(q));
  await flush();
}
function openShare(msg){
  const code=tripCode();
  let body;
  if(!sbOn()) body=`<p>공유 서버(Supabase)가 아직 연결되지 않았어요. 연결되면 여기서 공유 코드를 만들 수 있어요.</p>`;
  else if(code) body=`<p>이 기기는 공유 중이에요. 일정 편집(순서·켜기/끄기·시간·메모·추가한 장소), 장소 메모, 예약 체크가 공유 DB에 저장되고 같은 코드를 넣은 기기와 자동으로 맞춰져요 (15초마다, 앱으로 돌아올 때).</p>
    <div class="shrow"><input id="shCode" readonly value="${esc(code)}" aria-label="공유 코드"><button class="ebtn on" id="shCopy">코드 복사</button></div>
    <p class="muted">이 코드를 아는 사람은 일정을 보고 고칠 수 있어요. 둘만 아는 곳(카톡 나와의 채팅 등)으로 보내세요.</p>
    <div class="shrow"><button class="ebtn" id="shNow">지금 동기화</button><button class="ebtn warn" id="shOff">이 기기 공유 끊기</button></div>
    <p class="muted">상태: ${syncState.st==='ok'?'정상 · '+new Date(syncState.at).toLocaleTimeString():syncState.st==='err'?'오류 · '+esc(syncState.err):'대기'}</p>`;
  else body=`<p>일정 편집·장소 메모·예약 체크를 공유 DB에 저장하고 다른 기기(배우자 휴대폰 등)와 같이 보려면 공유 코드로 연결하세요. 지도 페이지가 공개 주소라서, 코드를 아는 기기만 읽고 쓸 수 있게 했어요.</p>
    <div class="shgrp"><b>처음 시작하는 기기</b><p class="muted">새 공유 코드를 만들고, 이 기기에서 바꾼 일정·메모를 올려요.</p><button class="ebtn on" id="shNew">새 공유 코드 만들기</button></div>
    <div class="shgrp"><b>이미 코드를 받았다면</b><p class="muted">받은 코드를 넣으면 공유된 내용을 불러와요. 이 기기에만 있던 메모·체크는 합쳐지고, 같은 날 일정이 둘 다 있으면 공유된 쪽을 따라요.</p><div class="shrow"><input id="shIn" placeholder="공유 코드 붙여넣기" autocomplete="off" aria-label="공유 코드 입력"><button class="ebtn on" id="shJoin">연결</button></div></div>`;
  mbox.innerHTML=`<div class="mhead"><h2 id="mTitle">일정 공유</h2><p>일정 편집·장소 메모·예약 체크를 DB에 저장하고 같이 보기</p><button class="mclose" aria-label="닫기">×</button></div>
    <div class="msec share">${msg?`<p class="shmsg">${esc(msg)}</p>`:''}${body}</div>`;
  mbox.querySelector('.mclose').onclick=closeModal;
  const $=id=>mbox.querySelector('#'+id);
  if($('shCopy')) $('shCopy').onclick=()=>{ const i=$('shCode'); i.select(); (navigator.clipboard?navigator.clipboard.writeText(i.value):Promise.reject()).then(()=>$('shCopy').textContent='복사했어요',()=>{ try{document.execCommand('copy'); $('shCopy').textContent='복사했어요';}catch(e){} }); };
  if($('shNow')) $('shNow').onclick=async()=>{ await syncPull(); openShare(syncState.st==='ok'?'동기화했어요':'동기화하지 못했어요: '+syncState.err); };
  if($('shOff')) $('shOff').onclick=()=>{ lsSet('tripCode',null); lsSet('syncQueue',null); setSync('off'); refreshAll(); openShare('이 기기의 공유를 끊었어요. 이 기기에 있는 일정·메모는 그대로 남아요.'); };
  if($('shNew')) $('shNew').onclick=async()=>{ const b=$('shNew'); b.disabled=true; b.textContent='만드는 중…';
    try{ const c=await rpc('create_trip',{}); lsSet('tripCode',c); await uploadAll(); setSync('ok'); refreshAll(); openShare('공유 코드를 만들었어요. 아래 코드를 다른 기기에서 넣으세요.'); }
    catch(e){ b.disabled=false; b.textContent='새 공유 코드 만들기'; openShare('코드를 만들지 못했어요: '+e.message); } };
  if($('shJoin')) $('shJoin').onclick=async()=>{ const c=$('shIn').value.trim(); if(!c) return;
    try{ const rows=await rpc('get_state',{p_code:c})||[]; lsSet('tripCode',c); lsSet('syncQueue',null);
      await uploadAll(new Set(rows.map(r=>r.key))); await syncPull(); refreshAll(); openShare('연결했어요. 공유된 일정·메모·예약 체크를 불러오고, 이 기기에만 있던 내용도 합쳤어요.'); }
    catch(e){ openShare('연결하지 못했어요. 코드를 확인해 주세요 ('+e.message+')'); } };
  modal.hidden=false;
}
window.openShare=openShare; window.shared=shared; window.whereSaved=whereSaved;
setTimeout(()=>{ const b=document.getElementById('syncBtn'); if(b){ b.onclick=()=>openShare(); } const bl=document.getElementById('syncLink'); if(bl) bl.onclick=()=>openShare(); setSync(tripCode()&&sbOn()?'wait':'off'); syncPull(); },0);
setInterval(()=>{ if(document.visibilityState==='visible') syncPull(); },15000);
document.addEventListener('visibilitychange',()=>{ if(document.visibilityState==='visible') syncPull(); });
const RES = __RES__;
const DISNEY = __DISNEY__;
const modal=document.getElementById('modal'), mbox=document.getElementById('mbox');
function closeModal(){ modal.hidden=true; }
modal.addEventListener('click',e=>{ if(e.target===modal) closeModal(); });
document.addEventListener('keydown',e=>{ if(e.key==='Escape'&&!modal.hidden) closeModal(); });
function openDisney(tab){
  const D=DISNEY; tab=tab||'time';
  const tabs=[['time','시간표'],['rides','어트랙션'],['food','식사'],['tips','팁']];
  let body='';
  if(tab==='time') body=`<ul class="mfacts">${D.facts.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`+D.timeline.map(x=>`<div class="tl"><span class="t">${esc(x.t)}</span><span class="w${/\(선택\)/.test(x.what)?' opt':''}">${esc(x.what)}<span class="pk">${esc(x.park)}</span></span><span class="n">${esc(x.note)}</span></div>`).join('');
  if(tab==='rides'){ const grp=v=>D.rides.filter(r=>r.v===v); body=['추천','선택','패스'].map(v=>`<div class="mgrp">${v==='패스'?'패스 (낙하·코스터·공포)':v} · ${grp(v).length}</div>`+grp(v).map(r=>`<div class="rd"><span class="v ${r.v}">${r.v}</span><span class="nm2">${esc(r.n)}${r.paris?'<span class="pr">파리 전용</span>':''}<span class="pkn">${esc(r.park)}</span></span><span class="why">${esc(r.why)}</span></div>`).join('')).join(''); }
  if(tab==='food') body=D.food.map(f=>`<div class="fd"><b>${esc(f.n)}</b><span>${esc(f.when)} · ${esc(f.where)}</span><div>${esc(f.what)}</div><span>${esc(f.tip)}</span></div>`).join('');
  if(tab==='tips') body=`<ul class="mfacts" style="color:var(--fg)">${D.tips.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`;
  mbox.innerHTML=`<div class="mhead"><h2 id="mTitle">${esc(D.title)}</h2><p>${esc(D.sub)}</p><button class="mclose" aria-label="닫기">×</button>
    <div class="mtabs" role="tablist">${tabs.map(([k,l])=>`<button role="tab" data-t="${k}" aria-selected="${k===tab}">${l}</button>`).join('')}</div></div>
    <div class="msec">${body}<p class="src" style="margin:8px 0 0">파크 운영·퍼레이드·쇼 시간은 공식 앱에서 당일 확인하세요. 어트랙션 정보는 일반적으로 알려진 내용 기준이에요.</p></div>`;
  mbox.querySelector('.mclose').onclick=closeModal;
  mbox.querySelectorAll('.mtabs button').forEach(b=>b.onclick=()=>{openDisney(b.dataset.t); mbox.scrollTop=0;});
  modal.hidden=false;
}
window.openDisney=openDisney;
const ST={must:'예약 필수',rec:'예약 추천',check:'확인 필요',done:'완료',none:'예약 불가',walk:'현장 탑승'};
const resKey=r=>'res:'+r.city+':'+r.d+':'+r.k+':'+r.what;
const isDone=r=>{ if(r.st==='done') return true; try{return localStorage.getItem(resKey(r))==='1';}catch(e){return false;} };
function curCityKey(){ return Object.keys(CITIES).find(k=>CITIES[k]===C); }
window.bookKeys=()=>{ const ck=curCityKey(); return new Set(RES.filter(r=>r.city===ck||(ck==='prague'&&r.city==='prague')).map(r=>r.k)); };
const dnum=d=>{const [m,dd]=d.split('/').map(Number); return m*100+dd;};
const tnum=t=>/^\d/.test(t)?parseInt(t.replace(':',''),10):9999;
function buildBook(){
  listEl.innerHTML='';
  const act=RES.filter(r=>r.st!=='none'&&r.st!=='walk');
  const cnt=k=>act.filter(r=>r.st===k&&!isDone(r)).length;
  const done=act.filter(isDone).length;
  const sm=document.createElement('div'); sm.className='bsum';
  sm.innerHTML=`<div class="row"><span class="st must">예약 필수</span> ${cnt('must')} <span class="st rec">예약 추천</span> ${cnt('rec')} <span class="st check">확인 필요</span> ${cnt('check')} <span class="st done">완료</span> ${done}</div>
    <div>다섯 도시 예약 항목을 날짜순으로 모았어요. 예약을 마치면 체크하세요 (${window.whereSaved?esc(whereSaved()):'이 기기에 저장'}). 줄을 누르면 지도에서 위치를 보여줘요.</div>`;
  listEl.appendChild(sm);
  const sorted=RES.map((r,i)=>({...r,i})).sort((a,b)=>dnum(a.d)-dnum(b.d)||tnum(a.time)-tnum(b.time));
  let last='';
  sorted.forEach(r=>{
    const city=CITIES[r.city]; const p=city.places.find(x=>x.k===r.k);
    if(r.d!==last){ last=r.d; const h=document.createElement('div'); h.className='bday'; h.textContent=r.d+' · '+city.name; listEl.appendChild(h); }
    const el=document.createElement('div'); const dn=isDone(r); el.className='bk'+(dn?' done':'');
    const offi=p&&p.links?(p.links.find(l=>/공식|관광청|예약/.test(l.t)&&!/유튜브|인스타/.test(l.t))||null):null;
    const gm=p?`https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(p.en+' '+city.en)}`:'';
    el.innerHTML=`<input type="checkbox" ${dn?'checked':''} ${r.st==='done'||r.st==='none'||r.st==='walk'?'disabled':''} aria-label="예약 완료 체크">
      <div class="bt"><span class="tm">${esc(r.time)}</span>${esc(p?p.n:r.k)} <span class="st ${r.st}">${ST[r.st]}</span></div>
      <div class="bw">${esc(r.what)}</div>
      <div class="bn">${esc(r.note||'')}</div>
      <div class="bl">${offi?`<a href="${esc(offi.u)}" target="_blank" rel="noopener">${esc(offi.t)} ↗</a>`:''}${gm?`<a href="${gm}" target="_blank" rel="noopener">구글 지도 ↗</a>`:''}</div>`;
    const cb=el.querySelector('input');
    cb.addEventListener('click',e=>{e.stopPropagation(); const v=cb.checked?'1':'0'; try{localStorage.setItem(resKey(r),v);}catch(_){} if(window.syncPush) syncPush(resKey(r),v); buildBook(); render();});
    el.querySelectorAll('a').forEach(a=>a.addEventListener('click',e=>e.stopPropagation()));
    el.addEventListener('click',()=>{ if(CITIES[r.city]!==C){ setCity(r.city); setMode('book'); } if(p) select(p.id,true); });
    listEl.appendChild(el);
  });
  const n=document.getElementById('bookN'); if(n) n.textContent=act.filter(r=>!isDone(r)).length;
}
const planCtl=document.getElementById('planCtl'), allCtl=document.getElementById('allCtl'), chips=document.getElementById('chips');
function buildControls(){
  planCtl.innerHTML='';
  PLAN.forEach((D,i)=>{
    const b=document.createElement('button');b.className='day';b.style.setProperty('--dc',D.color);
    b.setAttribute('aria-pressed',i===day);
    b.innerHTML=`<b>${D.d} ${D.w}${isEdited(i)?'<i class="edm" title="수정한 날"></i>':''}</b><span>${esc(D.title.split(' · ')[0])}</span>`;
    b.onclick=()=>{day=i;editing=false;planCtl.querySelectorAll('.day').forEach((x,j)=>x.setAttribute('aria-pressed',j===i));selected=null;card.hidden=true;build();fitTo(actStops(day).map(s=>BYK[s.k]).filter(Boolean),220);};
    planCtl.appendChild(b);
  });
  chips.innerHTML='';
  for(const k in CATS){
    const n=PLACES.filter(p=>p.c===k).length; if(!n)continue;
    const b=document.createElement('button');b.className='chip';b.setAttribute('aria-pressed',active.has(k));
    b.innerHTML=`<span class="dot" style="background:var(${CATS[k].v})"></span>${CATS[k].label}<span class="n">${n}</span>`;
    b.onclick=()=>{active.has(k)?active.delete(k):active.add(k);b.setAttribute('aria-pressed',active.has(k));build();render();};
    chips.appendChild(b);
  }
  document.getElementById('total').textContent=PLACES.length;
}
function setMode(m){
  if(m!=='all') pickDay=null;
  mode=m; selected=null; card.hidden=true;
  document.getElementById('tab-plan').setAttribute('aria-selected',m==='plan');
  document.getElementById('tab-all').setAttribute('aria-selected',m==='all');
  document.getElementById('tab-book').setAttribute('aria-selected',m==='book');
  planCtl.hidden=m!=='plan'; allCtl.hidden=m!=='all';
  build();
  if(m==='book'){ const bk=window.bookKeys(); fitTo(PLACES.filter(p=>bk.has(p.k)),200); return; }
  fitTo(m==='plan'?actStops(day).map(s=>BYK[s.k]).filter(Boolean):PLACES.filter(p=>p.lat>C.core[0]&&p.lat<C.core[2]&&p.lng>C.core[1]&&p.lng<C.core[3]),m==='plan'?220:150);
}
const cityTabs=document.getElementById('cityTabs');
function setCity(key){
  window.curCity=key; clearWalk();
  window.curCity=key; loadEdits(); editing=false; pickDay=null;
  C=CITIES[key]; PLACES=C.places; PLAN=C.plan; BYK={}; day=C.startDay||0; query=''; document.getElementById('q').value='';
  PLACES.forEach((p,i)=>{p.id=i;[p.x,p.y]=P(p.lat,p.lng);BYK[p.k]=p;});
  document.getElementById('sub').textContent=C.sub;
  cityTabs.querySelectorAll('button').forEach(b=>b.setAttribute('aria-selected',b.dataset.k===key));
  drawBase(); makePins(); buildControls(); setMode('plan');
  try{localStorage.setItem('city',key);}catch(e){}
}
Object.keys(CITIES).forEach(k=>{
  const b=document.createElement('button');b.role='tab';b.dataset.k=k;b.textContent=CITIES[k].label;
  b.onclick=()=>setCity(k); cityTabs.appendChild(b);
});
document.getElementById('tab-plan').onclick=()=>setMode('plan');
document.getElementById('tab-all').onclick=()=>setMode('all');
document.getElementById('tab-book').onclick=()=>setMode('book');
document.getElementById('q').addEventListener('input',e=>{query=e.target.value.trim().toLowerCase();build();render();});

let startCity='prague'; try{const s=localStorage.getItem('city'); if(s&&CITIES[s])startCity=s;}catch(e){}
setCity(startCity);
loadMaps();

// mobile sheet
(function(){
  const side=document.querySelector('.side'), grab=document.getElementById('grab'), head=document.querySelector('header.head');
  const mq=matchMedia('(max-width:760px)'); let state='half';
  const hFor=st=>{const vh=innerHeight; if(st==='peek') return Math.min(head.offsetHeight+30, vh*0.45); if(st==='full') return vh*0.88; return vh*0.56;};
  window.sheetHeight=()=>mq.matches?side.getBoundingClientRect().height:0;
  function set(st,px){
    if(!mq.matches){document.documentElement.style.removeProperty('--sheet-h');return;}
    if(st) state=st;
    document.documentElement.style.setProperty('--sheet-h',(px??hFor(state))+'px');
    side.dataset.sheet=state;
  }
  window.setSheet=set;
  const order=['peek','half','full'];
  let startY=null,startH=0,moved=0;
  grab.addEventListener('pointerdown',e=>{if(!mq.matches)return; startY=e.clientY; startH=side.getBoundingClientRect().height; moved=0; side.classList.add('dragging'); grab.setPointerCapture(e.pointerId);});
  grab.addEventListener('pointermove',e=>{if(startY===null)return; const dy=startY-e.clientY; moved=Math.max(moved,Math.abs(dy)); const h=Math.max(90,Math.min(innerHeight*0.92,startH+dy)); document.documentElement.style.setProperty('--sheet-h',h+'px');});
  const end=e=>{ if(startY===null)return; side.classList.remove('dragging');
    const h=side.getBoundingClientRect().height; startY=null;
    if(moved<6){ if(!card.hidden){ set('peek'); return; } set(order[(order.indexOf(state)+1)%3]); return; }
    let best='half',bd=1e9; for(const st of order){const d=Math.abs(hFor(st)-h); if(d<bd){bd=d;best=st;}} set(best); };
  grab.addEventListener('pointerup',end); grab.addEventListener('pointercancel',end);
  new MutationObserver(()=>{ if(mq.matches && !card.hidden) set('peek'); }).observe(card,{attributes:true,attributeFilter:['hidden']});
  mq.addEventListener('change',()=>set()); addEventListener('resize',()=>set());
  set('half');
  // 목록을 터치하면 목록 펼치기, 지도를 터치하면 지도 넓히기 (모바일)
  // 장소 줄을 탭하면 카드가 열리며 지도가 넓어지므로 바로 펼치지 않고, 끌어서 스크롤할 때 펼침
  let touching=false;
  const nearGrab=e=>e.clientY-side.getBoundingClientRect().top<40;
  side.addEventListener('pointerdown',e=>{ touching=!nearGrab(e)&&card.hidden; if(!mq.matches||e.target.closest('.grab')||nearGrab(e)||!card.hidden||state==='full') return;
    const rowTap=e.target.closest('#list [data-id]')&&!e.target.closest('.stop.editing');
    if(!rowTap) set('full'); },{passive:true});
  side.addEventListener('touchstart',e=>{touching=card.hidden&&!(e.touches[0]&&e.touches[0].clientY-side.getBoundingClientRect().top<40);},{passive:true});
  addEventListener('touchend',()=>{touching=false;},{passive:true}); addEventListener('mouseup',()=>{touching=false;},{passive:true});
  listEl.addEventListener('scroll',()=>{ if(touching&&card.hidden&&mq.matches&&state!=='full') set('full'); },{passive:true});
  // 장소 카드를 탭하면 시트를 최소로 내려 카드를 크게
  card.addEventListener('pointerdown',e=>{ if(!mq.matches||state==='peek'||e.target.closest('.x')) return; set('peek'); },{passive:true});
  const wrap=document.getElementById('wrap');
  if(wrap) wrap.addEventListener('pointerdown',e=>{ if(!mq.matches||e.target.closest('.card,.ctl,.setup,.notice')||state==='peek') return; set('peek'); },{passive:true});
})();
