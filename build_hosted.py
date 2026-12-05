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
</script>
</body>''')
open('/home/claude/misalignment-estimator/index.html','w').write(s)
print("built",len(s))
