"""Build the GitHub Pages copy (misalignment-estimator/index.html) from the artifact source."""
s=open('/home/claude/misalignment-model.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
rep('<html lang="en">','<html lang="en" data-theme="light">')
rep('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1">\n<script>if(window.parent!==window)document.documentElement.classList.add("embedded")</script>')
rep('href="https://www.flagandfrontier.com/contact" target="_blank" rel="noopener"','href="https://www.flagandfrontier.com/contact" target="_top"')
k=s.rindex('</style>')
s=s[:k]+'\n/* On flagandfrontier.com the site nav and hero replace the tool banner, and the page background shows through */\nhtml.embedded header.top{display:none}\nhtml.embedded,html.embedded body{background:transparent}\n'+s[k:]
rep('</body>','''<script>
/* When embedded on flagandfrontier.com, tell the page how tall the tool is so the frame never scrolls */
(function(){if(window.parent===window)return;let last=0;const send=()=>{const h=Math.ceil(document.documentElement.getBoundingClientRect().height);if(h&&h!==last){last=h;parent.postMessage({type:"fnf-estimator-height",height:h},"*");}};
try{new ResizeObserver(send).observe(document.documentElement);}catch(e){setInterval(send,500);}addEventListener("load",send);send();})();
/* Usage events for flagandfrontier.com: the page that embeds the tool forwards these to Google Analytics.
   No names or exact figures leave the tool, only coarse bands (revenue, headcount) and which scenarios are on. */
(function(){if(window.parent===window)return;
const ev=(name,params)=>{try{parent.postMessage({type:"fnf-estimator-event",name:name,params:params||{}},"*");}catch(e){}};
const band=(v,cuts,labels)=>{for(let i=0;i<cuts.length;i++)if(v<cuts[i])return labels[i];return labels[labels.length-1];};
const ctx=()=>{try{const $=id=>document.getElementById(id),num=v=>parseFloat(String(v||"").replace(/[^0-9.]/g,""))||0,
  on=id=>$(id)&&$(id).getAttribute("aria-checked")==="true",ai=on("aiOn"),al=on("alOn"),rev=num($("rev").value)*1e6,emp=num($("emp").value);
  return{revenue_band:band(rev,[5e7,2.5e8,1e9],["under_50m","50m_to_250m","250m_to_1b","over_1b"]),
  employees_band:band(emp,[100,500,2000],["under_100","100_to_499","500_to_1999","2000_plus"]),
  scenarios:ai&&al?"both":ai?"ai_powered_teams":al?"alignment_effort":"none",
  departments:num($("count").textContent),company_named:$("cname").value.trim()?"yes":"no"};}catch(e){return{};}};
let engaged=false;const seen=new Set();
const touch=field=>{if(!engaged){engaged=true;ev("estimator_engaged",{first_action:field});}
  if(!seen.has(field)){seen.add(field);ev("estimator_input",{field:field});}};
addEventListener("load",()=>ev("estimator_loaded"));
document.addEventListener("click",e=>{const t=e.target.closest&&e.target.closest("button,a");if(!t)return;
  if(t.id==="aiOn"||t.id==="alOn"){const on=t.getAttribute("aria-checked")==="true";touch(t.id==="aiOn"?"ai_toggle":"alignment_toggle");
    ev("estimator_scenario",Object.assign(ctx(),{scenario:t.id==="aiOn"?"ai_powered_teams":"alignment_effort",state:on?"on":"off"}));}
  else if(t.id==="exp")ev("estimator_pdf_export",ctx());
  else if(t.classList.contains("ctab"))ev("estimator_cta_click",ctx());
  else if(["plus","minus","rand","reset"].indexOf(t.id)>=0)touch("departments");
  else if(t.classList.contains("sb"))touch(t.dataset.k==="rev"?"revenue":"cost_per_employee");});
document.addEventListener("change",e=>{const t=e.target,id=t.id||"";
  const f=id==="cname"?"company_name":id==="rev"?"revenue":id==="cpp"?"cost_per_employee":id==="emp"?"total_employees":
    ["ai","eff","spend"].indexOf(id)>=0?"ai_settings":id==="align"?"alignment_level":id==="cpl"?"interdependence":t.closest&&t.closest("#depts")?"departments":"";if(f)touch(f);});
})();
</script>
</body>''')
open('/home/claude/misalignment-estimator/index.html','w').write(s)
print("built",len(s))
