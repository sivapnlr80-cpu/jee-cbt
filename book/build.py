# Build book.html from the Formula Book doc exported as markdown.
# Usage: python3 book/build.py book/formula-book.md book.html
import sys, re, subprocess, datetime
md, out = sys.argv[1], sys.argv[2]
upd = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).strftime('%d %b %Y')
frag = subprocess.run(['pandoc', md, '-f', 'gfm', '-t', 'html'], capture_output=True, text=True, check=True).stdout
# drop the H1 + updated line (shown in the header instead)
frag = re.sub(r'<h1[^>]*>.*?</h1>', '', frag, count=1, flags=re.S)
frag = re.sub(r'<p>(Updated:|As of)[^<]*</p>', '', frag, count=1)
# give every h2 a simple id for the chapter menu
n = [0]
def h2(m):
    n[0] += 1
    return '<h2 id="c%d">%s</h2>' % (n[0], m.group(1))
frag = re.sub(r'<h2[^>]*>(.*?)</h2>', h2, frag, flags=re.S)
frag = re.sub(r'<h3 id="[^"]*">', '<h3>', frag)

howto = '''<div class="howto"><b>📱 App లో ఈ book ఎలా వాడాలి</b>
<ol>
<li><b>Chapters</b> menu నుండి ఆ రోజు paper chapters కి వెళ్ళు (paper కి ముందు 15 నిమిషాలు).</li>
<li><b>Formula దాచు</b> బటన్ నొక్కితే Formula column కనిపించదు — "గుర్తు" column చూసి formula నోటితో చెప్పు, తర్వాత row tap చేసి check చేయి.</li>
<li>గుర్తు రాని / report లో తప్పు వచ్చిన row పక్కన <b>☆</b> tap చేయి → ★ అవుతుంది. <b>★ మాత్రమే</b> నొక్కితే star rows మాత్రమే — exam ముందు వారం ఇవే చదువు.</li>
<li><b>Search</b> లో ఏ పదం అయినా (e.g. "Zener", "pKa", "parabola") type చేస్తే ఆ rows మాత్రమే.</li>
<li>Constants card ని రోజూ ఒకసారి; exam రోజు మొదటి నిమిషంలో rough sheet మీద రాసుకో.</li>
</ol>
<p class="muted">Stars ఈ phone లో మాత్రమే save అవుతాయి. Book update అయితే internet ఉన్నప్పుడు app దానంతట అదే కొత్తది చూపిస్తుంది; offline లో కూడా పని చేస్తుంది.</p></div>'''

html = '''<!doctype html>
<html lang="te"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Formula Book · Teju</title>
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon.svg">
<style>
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 "Segoe UI",Arial,sans-serif;background:#eef1f5;color:#222}
header{position:sticky;top:0;z-index:5;background:#1f4e8c;color:#fff;padding:8px 12px;display:flex;flex-wrap:wrap;align-items:center;gap:8px}
header b{font-size:17px;flex:1;min-width:150px}
button,select,input{font:inherit;padding:6px 10px;border:1px solid #999;background:#f6f6f6;border-radius:4px;color:#222}
header button.on{background:#e67e22;color:#fff;border-color:#e67e22}
#q{flex:1;min-width:120px}#toc{max-width:260px}
main{max-width:1100px;margin:14px auto;background:#fff;padding:16px 20px;border-radius:6px;box-shadow:0 1px 4px #0002}
h2{color:#1f4e8c;border-bottom:2px solid #1f4e8c;padding-bottom:4px;margin-top:28px;scroll-margin-top:110px}
h3{color:#2e5b97;margin:20px 0 6px;scroll-margin-top:110px}
table{border-collapse:collapse;width:100%;margin:6px 0 14px;font-size:14px}
th{background:#e8edf4;text-align:left}
th,td{border:1px solid #ccd3dd;padding:6px 8px;vertical-align:top}
tr.hit td{background:#fff8d6}
td.st{width:34px;text-align:center;cursor:pointer;font-size:18px;color:#e67e22;user-select:none}
.hideF td.fcol{color:transparent;background:repeating-linear-gradient(45deg,#eef1f5,#eef1f5 6px,#e3e8ef 6px,#e3e8ef 12px)}
.hideF tr.show td.fcol{color:inherit;background:#eaf6ec}
.howto{background:#eef6ff;border:1px solid #b9d3f3;border-radius:6px;padding:10px 14px;margin-bottom:10px}
.muted{color:#666;font-size:13px}
.gone{display:none}
#upd{color:#cfe;font-size:13px}
@media (max-width:700px){
 header{padding:6px 8px;gap:6px} header b{font-size:15px;min-width:0} #upd{display:none} header button,header select,header input{padding:5px 7px;font-size:14px} #toc{order:5;flex:1 1 40%;max-width:none;min-width:0} #q{order:6;flex:1 1 50%} header b{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 main{margin:0;border-radius:0;padding:10px 12px}
 table,thead,tbody,tr,td{display:block;width:100%}
 thead{display:none}
 tr{border:1px solid #ccd3dd;border-radius:6px;margin:0 0 10px;padding:4px 30px 4px 6px;position:relative}
 td{border:0;border-bottom:1px dashed #e0e4ea;padding:4px 2px 4px 0}
 td:last-child{border-bottom:0}
 td[data-l]:before{content:attr(data-l);display:block;font-size:12px;font-weight:700;color:#1f4e8c}
 td.st{position:absolute;right:4px;top:2px;width:auto;border:0}
}
@media (prefers-color-scheme:dark){
 body{background:#14181f;color:#e6e9ee} main{background:#1c222b;box-shadow:none}
 th{background:#25303d} th,td{border-color:#36414f} h2,h3{color:#8fb8ff} h2{border-color:#8fb8ff}
 .howto{background:#1d2a3a;border-color:#34506f} .muted{color:#9aa4b0}
 tr.hit td{background:#3a3418} button,select,input{background:#2a313b;color:#e6e9ee;border-color:#4a5562}
 .hideF td.fcol{background:repeating-linear-gradient(45deg,#232a33,#232a33 6px,#2b333e 6px,#2b333e 12px)}
 .hideF tr.show td.fcol{background:#1f3326}
 @media (max-width:700px){tr{border-color:#36414f} td{border-bottom-color:#2b333e}}
}
</style></head><body>
<header><button onclick="location.href='./'">← Home</button><b>📘 Formula Book</b><span id="upd">Updated ''' + upd + '''</span><button id="bF" onclick="toggleF()">Formula దాచు</button><button id="bS" onclick="toggleS()">★ మాత్రమే</button>
<select id="toc" onchange="if(this.value){location.hash=this.value;this.selectedIndex=0}"><option value="">Chapters ▾</option></select>
<input id="q" type="search" placeholder="Search: Zener, pKa…"></header>
<main id="book">''' + howto + frag + '''</main>
<script>
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
var stars={};try{stars=JSON.parse(ls('book_stars')||'{}')||{}}catch(e){stars={}}
var book=document.getElementById('book'),toc=document.getElementById('toc');
book.querySelectorAll('h2').forEach(function(h){var o=document.createElement('option');o.value='#'+h.id;o.textContent=h.textContent;toc.appendChild(o)});
book.querySelectorAll('table').forEach(function(t,ti){
  var heads=[].map.call(t.querySelectorAll('thead th'),function(th){return th.textContent.trim()});
  var fIdx=heads.findIndex(function(h){return /^(Formula|Rule|Value)/i.test(h)});
  var hr=t.querySelector('thead tr');if(hr){var th=document.createElement('th');th.textContent='★';hr.insertBefore(th,hr.firstChild)}
  t.querySelectorAll('tbody tr').forEach(function(tr,ri){
    var tds=tr.querySelectorAll('td');tds.forEach(function(td,i){if(heads[i])td.setAttribute('data-l',heads[i]);if(i===fIdx)td.className='fcol'});
    var id=ti+'_'+ri;tr.dataset.id=id;
    var s=document.createElement('td');s.className='st';s.textContent=stars[id]?'★':'☆';
    s.onclick=function(e){e.stopPropagation();if(stars[id])delete stars[id];else stars[id]=1;s.textContent=stars[id]?'★':'☆';ls('book_stars',JSON.stringify(stars))};
    tr.insertBefore(s,tr.firstChild);
    tr.onclick=function(){tr.classList.toggle('show')};
  })});
var hideF=false,onlyS=false;
function toggleF(){hideF=!hideF;book.classList.toggle('hideF',hideF);document.getElementById('bF').classList.toggle('on',hideF);document.getElementById('bF').textContent=hideF?'Formula చూపించు':'Formula దాచు'}
function toggleS(){onlyS=!onlyS;document.getElementById('bS').classList.toggle('on',onlyS);filter()}
function filter(){
  var q=document.getElementById('q').value.trim().toLowerCase();
  book.querySelectorAll('tbody tr').forEach(function(tr){
    var ok=(!q||tr.textContent.toLowerCase().indexOf(q)>=0)&&(!onlyS||stars[tr.dataset.id]);
    tr.classList.toggle('gone',!ok);tr.classList.toggle('hit',!!q&&ok)});
  var any=!!q||onlyS;
  book.querySelectorAll('table').forEach(function(t){var vis=t.querySelectorAll('tbody tr:not(.gone)').length;t.classList.toggle('gone',any&&!vis)});
  book.querySelectorAll('.howto, main > p, main > ul, main > ol').forEach(function(el){el.classList.toggle('gone',any)});
  var kids=[].slice.call(book.children),curH2=null,curH3=null,h2vis=false;
  function closeH2(){if(curH2)curH2.classList.toggle('gone',any&&!h2vis)}
  kids.forEach(function(el){
    if(el.tagName==='H2'){closeH2();curH2=el;h2vis=false;curH3=null}
    else if(el.tagName==='H3'){curH3=el;el.classList.toggle('gone',any)}
    else if(el.tagName==='TABLE'&&!el.classList.contains('gone')){h2vis=true;if(curH3)curH3.classList.remove('gone')}});
  closeH2();
}
document.getElementById('q').addEventListener('input',filter);
function hm(){var h=document.querySelector('header').offsetHeight+8;book.querySelectorAll('h2,h3').forEach(function(x){x.style.scrollMarginTop=h+'px'})}hm();addEventListener('resize',hm);
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});
</script></body></html>'''
open(out, 'w', encoding='utf-8').write(html)
print('ok', n[0], 'chapters')
