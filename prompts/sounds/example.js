/* ---------- sounds: music, study noise and effects. Without sound the game goes on as before ---------- */
const SONGS=[["bluebonnet","Bluebonnet"],["forget-me-not","Forget Me Not"],["etirwer","Etirwer"]],
  NOISES=[["rain","Rain at the window"],["wind","Wind in pine trees"],["forest","Quiet forest"],["library","Quiet library"],["fire","Fireplace"]];
const snd=()=>({music:"",noise:"",fx:true,musicVol:30,noiseVol:40,...S.set?.sound});
const setSnd=o=>{S.set={...S.set,sound:{...snd(),...o}};save();loops()};
let AC=null,tapped=false,played=false;const BUF={},LOOP={};
const ctx=()=>{if(tapped&&!AC)try{AC=new(window.AudioContext||window.webkitAudioContext)()}catch(e){}return AC};
const load=f=>BUF[f]||(BUF[f]=fetch(`art/sound/${f}.mp3`).then(r=>r.ok?r.arrayBuffer():Promise.reject()).then(b=>AC.decodeAudioData(b)).catch(()=>{delete BUF[f];return null}));
const start=(b,vol,loop)=>{const s=AC.createBufferSource(),g=AC.createGain();s.buffer=b;s.loop=loop;g.gain.value=vol;s.connect(g).connect(AC.destination);s.start();return{s,g}};
async function sfx(f,wait=0){played=true;if(!snd().fx||document.hidden||!ctx())return;const b=await load(f);if(b)setTimeout(()=>start(b,.5,false),wait)}
const roofFixed=()=>{sfx("roof");sfx("finished",700)};
/* one song and one noise at most. A new choice stops the old one and frees its memory */
function loops(){if(!ctx())return;const o=snd();for(const k of["music","noise"]){const L=LOOP[k],v=(o[k+"Vol"]/100)**2;
  if(L&&L.f===o[k]){if(L.on)L.on.g.gain.value=v;continue}
  if(L){L.on?.s.stop();delete BUF[L.f];delete LOOP[k]}
  if(o[k]){const M=LOOP[k]={f:o[k]};load(M.f).then(b=>{if(LOOP[k]!==M)return;if(!b)return delete LOOP[k];M.on=start(b,(snd()[k+"Vol"]/100)**2,true)})}}}
/* browsers allow sound only after a tap or a key. A button clicks, unless it plays a sound of its own */
addEventListener("click",e=>{tapped=true;if(ctx()?.state==="suspended")AC.resume();loops();played=false;if(e.target.closest?.("button"))setTimeout(()=>played||sfx("click"),30)},true);
document.addEventListener("visibilitychange",()=>{if(AC)document.hidden?AC.suspend():AC.resume()});
const soundGroup=()=>{const o=snd(),list=(k,none,L)=>`<select id=snd-${k}><option value="">${none}</option>${L.map(([f,t])=>`<option value="${f}"${o[k]===f?" selected":""}>${t}</option>`).join("")}</select>`,vol=(k,t)=>`<input type=range id=snd-${k}Vol min=0 max=100 step=5 value=${o[k+"Vol"]} aria-label="${t}">`;
  return `<div class=snd><label for=snd-music>Music</label>${list("music","Off",SONGS)}${vol("music","Music volume")}<label for=snd-noise>Study noise</label>${list("noise","Off",NOISES)}${vol("noise","Study noise volume")}<label for=snd-fx>Sound effects</label><input type=checkbox id=snd-fx${o.fx?" checked":""}></div>`};
const wireSound=()=>{for(const k of["music","noise"]){$("snd-"+k).onchange=e=>setSnd({[k]:e.target.value});$(`snd-${k}Vol`).oninput=e=>setSnd({[k+"Vol"]:+e.target.value})}$("snd-fx").onchange=e=>setSnd({fx:e.target.checked})};
