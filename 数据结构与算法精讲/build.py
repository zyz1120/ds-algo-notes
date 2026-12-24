# -*- coding: utf-8 -*-
"""把 chapters/part*.html 合并成单文件讲义"""
import re, pathlib

BASE = pathlib.Path(__file__).parent
OUT = BASE.parent / "数据结构与算法全书精讲.html"

parts = sorted((BASE / "chapters").glob("part*.html"))
body = "\n".join(p.read_text(encoding="utf-8") for p in parts)

# 提取 h2 生成侧栏导航
navs = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)
items = []
for hid, txt in navs:
    t = re.sub(r"<[^>]+>", "", txt).strip()
    items.append(f'<a class="nav-item" href="#{hid}"><span>{t}</span></a>')
nav_html = "\n".join(items)

CSS = """
:root{
  --bg:#f4f5f7; --paper:#ffffff; --ink:#1f2328; --ink2:#3d4450; --muted:#6b7280;
  --line:#e3e6ea; --line2:#eef0f3;
  --brand:#1d4ed8; --brand-soft:#eef3ff;
  --accent:#b45309; --accent-soft:#fdf4e7;
  --green:#0f7b52; --green-soft:#eaf7f1;
  --red:#b42318; --red-soft:#fdeeed;
  --code-bg:#f8f9fb; --code-line:#e6e9ee;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:system-ui,-apple-system,"Segoe UI","Microsoft YaHei","PingFang SC",sans-serif;
  font-size:16.5px; line-height:1.9; -webkit-font-smoothing:antialiased;
}
#progress{position:fixed;top:0;left:0;height:3px;width:0;background:linear-gradient(90deg,#1d4ed8,#7c3aed);z-index:99;transition:width .1s}

/* 侧栏 */
#sidebar{
  position:fixed;top:0;left:0;width:282px;height:100vh;overflow-y:auto;
  background:var(--paper);border-right:1px solid var(--line);padding:22px 14px 60px;z-index:50;
}
#sidebar::-webkit-scrollbar{width:6px}
#sidebar::-webkit-scrollbar-thumb{background:#d6dae0;border-radius:3px}
.side-title{font-size:15px;font-weight:700;letter-spacing:.5px;padding:0 10px 4px;color:var(--ink)}
.side-sub{font-size:12px;color:var(--muted);padding:0 10px 14px;line-height:1.6}
#search{
  width:100%;padding:8px 10px;margin:0 0 12px;border:1px solid var(--line);border-radius:8px;
  font-size:13px;font-family:inherit;background:#fafbfc;color:var(--ink);outline:none;
}
#search:focus{border-color:#b9c8ee;background:#fff;box-shadow:0 0 0 3px #eef3ff}
.nav-item{
  display:block;padding:7px 10px;margin:1px 0;border-radius:7px;text-decoration:none;
  color:var(--ink2);font-size:13.5px;line-height:1.5;border-left:2px solid transparent;
}
.nav-item:hover{background:#f3f5f9;color:var(--brand)}
.nav-item.active{background:var(--brand-soft);color:var(--brand);font-weight:600;border-left-color:var(--brand)}
.nav-item .n{display:inline-block;min-width:22px;color:#9aa3af;font-variant-numeric:tabular-nums}

/* 主体 */
main{margin-left:282px;padding:46px 40px 120px;}
.wrap{max-width:860px;margin:0 auto;background:var(--paper);border:1px solid var(--line);
  border-radius:16px;padding:52px 58px 70px;box-shadow:0 1px 2px rgba(16,24,40,.04),0 12px 32px -18px rgba(16,24,40,.12)}

h1{font-size:31px;line-height:1.35;margin:0 0 6px;letter-spacing:-.3px}
h2{
  font-size:24px;margin:64px 0 18px;padding:12px 0 12px 16px;border-left:5px solid var(--brand);
  background:linear-gradient(90deg,#f7f9ff,#fff);border-radius:0 8px 8px 0;scroll-margin-top:20px;
}
h2:first-of-type{margin-top:8px}
h3{font-size:19px;margin:38px 0 10px;color:#111827;scroll-margin-top:20px}
h3::before{content:"▍";color:var(--brand);margin-right:6px;font-size:15px;vertical-align:2px}
h4{font-size:16.5px;margin:26px 0 8px;color:#111827}
p{margin:12px 0}
ul,ol{margin:12px 0;padding-left:26px}
li{margin:6px 0}
strong{color:#0b1220;font-weight:700}
a{color:var(--brand)}
code{font-family:"Cascadia Code",Consolas,"Courier New",monospace;font-size:.9em;
  background:#f1f3f6;padding:1px 5px;border-radius:4px;color:#b42318}
pre{
  background:var(--code-bg);border:1px solid var(--code-line);border-left:4px solid #94a3c8;
  border-radius:8px;padding:14px 16px;overflow-x:auto;margin:16px 0;line-height:1.7;
}
pre code{background:none;padding:0;color:#24292f;font-size:13.2px}
.k{color:#8b1a8b} /* keyword */
.ty{color:#0550ae} /* type */
.cm{color:#6a737d;font-style:italic} /* comment */
.st{color:#0a7d3e} /* string */
.fn{color:#8250df}

table{border-collapse:collapse;width:100%;margin:18px 0;font-size:14.5px}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{background:#f6f8fb;font-weight:700;color:#111827}
tr:nth-child(even) td{background:#fcfcfd}

.box{border-radius:10px;padding:14px 18px;margin:18px 0;border:1px solid;font-size:15.5px}
.box .bt{font-weight:700;display:block;margin-bottom:4px;font-size:14px;letter-spacing:.3px}
.analogy{background:var(--green-soft);border-color:#c9e9da}
.analogy .bt{color:var(--green)}
.tip{background:var(--brand-soft);border-color:#d3e0ff}
.tip .bt{color:var(--brand)}
.warn{background:var(--accent-soft);border-color:#f2ddb9}
.warn .bt{color:var(--accent)}
.exam{background:var(--red-soft);border-color:#f6cfcb}
.exam .bt{color:var(--red)}

.formula{background:#fbfbfd;border:1px dashed #cfd6e0;border-radius:8px;padding:12px 16px;margin:14px 0;
  font-family:"Cambria Math",Georgia,serif;font-size:16px;text-align:center}

.card-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}
@media(max-width:760px){.card-grid{grid-template-columns:1fr}}
.mini{border:1px solid var(--line);border-radius:10px;padding:12px 15px;background:#fcfdff}
.mini b{display:block;font-size:14.5px;margin-bottom:2px;color:var(--brand)}
.mini span{font-size:14px;color:var(--ink2);line-height:1.7}

.kv{display:flex;gap:10px;font-size:15px;margin:8px 0}
.kv .kk{flex:0 0 96px;color:var(--muted)}

.hr{height:1px;background:var(--line);margin:52px 0}
.tag{display:inline-block;font-size:12px;padding:1px 8px;border-radius:999px;
  background:var(--brand-soft);color:var(--brand);margin-right:6px;vertical-align:2px;font-weight:600}
.tag.hot{background:var(--red-soft);color:var(--red)}
.tag.easy{background:var(--green-soft);color:var(--green)}

.check{background:#fbfbfc;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:26px 0}
.check .ch{font-weight:700;font-size:14px;color:var(--accent);letter-spacing:.5px;margin-bottom:8px}
.check ol{margin:0;padding-left:22px}
.check li{font-size:15px;margin:5px 0}
details{background:#fbfbfc;border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}
summary{cursor:pointer;font-weight:600;font-size:15px;color:var(--brand)}
details p{margin:8px 0 0;font-size:15px}

.cover{border-bottom:1px solid var(--line);padding-bottom:26px;margin-bottom:6px}
.cover .meta{color:var(--muted);font-size:14px;margin-top:10px;line-height:1.9}
.cover .badge{display:inline-block;background:#111827;color:#fff;font-size:12px;padding:3px 10px;border-radius:6px;letter-spacing:.5px;margin-bottom:14px}

#top{position:fixed;right:26px;bottom:26px;width:42px;height:42px;border-radius:50%;
  background:#111827;color:#fff;border:none;cursor:pointer;font-size:18px;display:none;z-index:60;box-shadow:0 6px 18px rgba(0,0,0,.2)}
#top:hover{background:var(--brand)}

@media(max-width:1100px){
  #sidebar{transform:translateX(-100%);transition:transform .25s}
  #sidebar.open{transform:none}
  main{margin-left:0;padding:24px 16px 100px}
  .wrap{padding:32px 22px 50px;border-radius:12px}
  h1{font-size:25px}
  h2{font-size:20px;margin-top:44px}
}
#menu{display:none;position:fixed;left:14px;top:14px;z-index:70;width:40px;height:40px;border-radius:10px;
  border:1px solid var(--line);background:#fff;font-size:17px;cursor:pointer}
@media(max-width:1100px){#menu{display:block}}
@media print{
  #sidebar,#top,#progress,#menu{display:none!important}
  main{margin:0;padding:0}
  .wrap{border:none;box-shadow:none;padding:0;max-width:none}
  body{background:#fff;font-size:11.5pt}
  h2{page-break-before:auto}
  pre,table,.box{page-break-inside:avoid}
}
"""

JS = """
const items=[...document.querySelectorAll('.nav-item')];
const secs=[...document.querySelectorAll('h2[id]')];
function onScroll(){
  const st=window.scrollY||document.documentElement.scrollTop;
  const h=document.documentElement.scrollHeight-window.innerHeight;
  document.getElementById('progress').style.width=(h>0?st/h*100:0)+'%';
  let cur=secs[0];
  for(const s of secs){ if(s.getBoundingClientRect().top<=120) cur=s; }
  items.forEach(a=>a.classList.toggle('active', a.getAttribute('href')==='#'+(cur&&cur.id)));
  document.getElementById('top').style.display= st>600?'block':'none';
}
window.addEventListener('scroll',onScroll,{passive:true});
window.addEventListener('load',onScroll);
document.getElementById('top').onclick=()=>window.scrollTo({top:0,behavior:'smooth'});
document.getElementById('search').addEventListener('input',e=>{
  const q=e.target.value.trim();
  items.forEach(a=>{a.style.display=(!q||a.textContent.includes(q))?'':'none'});
});
document.getElementById('menu').onclick=()=>document.getElementById('sidebar').classList.toggle('open');
document.querySelectorAll('.nav-item').forEach(a=>a.onclick=()=>{
  if(window.innerWidth<=1100) document.getElementById('sidebar').classList.remove('open');
});
"""

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>数据结构与算法 · 全书精讲（周建涛 主编）</title>
<style>{CSS}</style>
</head>
<body>
<div id="progress"></div>
<button id="menu">☰</button>
<aside id="sidebar">
  <div class="side-title">数据结构与算法</div>
  <div class="side-sub">周建涛 等 主编 · 清华大学出版社<br>全书 11 章 · 大白话精讲版</div>
  <input id="search" placeholder="搜章节标题…">
  {nav_html}
</aside>
<main>
<div class="wrap">
{body}
</div>
</main>
<button id="top">↑</button>
<script>{JS}</script>
</body>
</html>
"""
OUT.write_text(html, encoding="utf-8")
print(f"合并 {len(parts)} 个片段 -> {OUT}")
print(f"总字符数：{len(html)}")
print("导航项：", len(items))
