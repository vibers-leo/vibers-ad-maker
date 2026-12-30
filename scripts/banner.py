import argparse, base64, html, json, re, shutil, struct, subprocess, tempfile
from pathlib import Path
from urllib.parse import urlsplit

root = Path.cwd().resolve()
skip = {'node_modules','.next','.git','dist','build','uploads','private'}
types = {'.svg':'svg+xml','.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp'}
p = argparse.ArgumentParser()
for key in ('name','title','cta','url','logo','photo','out','detail'):
    p.add_argument('--'+key)
p.add_argument('--color', default='#193B37')
p.add_argument('--light', action='store_true')
p.add_argument('--studio',action='store_true')
p.add_argument('--editorial',action='store_true')
a = p.parse_args()
if a.editorial and (a.studio or not a.photo or not a.detail):
    p.error('Use --editorial with --photo and --detail, without --studio')
if a.studio and not (a.photo and a.detail):
    p.error('--studio requires --photo and --detail')

def scan(folder, depth=0):
    for f in sorted(folder.iterdir()):
        if f.is_symlink() or f.name in skip or f.name.startswith('.'):
            continue
        if f.is_dir() and depth < 4:
            yield from scan(f, depth+1)
        elif f.suffix.lower() in types and re.search('logo|icon|hero|product|screen|cover|mockup',f.name,re.I):
            yield str(f.relative_to(root))

if not a.name:
    for d in ('public','assets','src/assets','static','images'):
        f = root/d
        if f.is_dir() and f.resolve()==f:
            print(*list(scan(f))[:40], sep='\n')
    p.exit()
if not re.fullmatch('#[0-9a-fA-F]{6}',a.color):
    p.error('color must be #RRGGBB')
if a.url:
    u=urlsplit(a.url)
    if u.scheme!='https' or not u.hostname or u.username is not None:
        p.error('public HTTPS URL required')
lines=(a.title or '').split('|')
if len(lines)>2 or any(not x.strip() or len(x)>20 for x in lines+[a.name]) or not a.cta or len(a.cta)>18:
    p.error('제목 1~2줄 각 20자 이하, 이름 20자 이하, CTA 18자 이하')
def asset(s,cls):
    if not s:
        return ''
    f=(root/s).resolve()
    if not f.is_relative_to(root) or skip.intersection(f.relative_to(root).parts) or f.suffix.lower() not in types or f.stat().st_size>12000000:
        p.error('프로젝트 내부 PNG/JPEG/WebP/SVG 12MB 이하만 가능')
    return f'<img class="{cls}" src="data:image/{types[f.suffix.lower()]};base64,{base64.b64encode(f.read_bytes()).decode()}">'
logo=asset(a.logo,'logo') or '<b>'+html.escape(a.name)+'</b>'
photo=asset(a.photo,'photo')
chrome=next((shutil.which(c) for c in ['google-chrome','chromium','chromium-browser','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','C:/Program Files/Google/Chrome/Application/chrome.exe'] if shutil.which(c)),None)
if not chrome:
    p.error('Chrome or Chromium required')
out=Path(a.out or 'ad-export')
if not out.resolve().is_relative_to(root):
    p.error('output outside project')
out.mkdir(exist_ok=False)
for kind,w,h in [('pc',1600,191),('mobile',640,232)]:
    mobile=kind=='mobile'
    title=('<br>' if mobile else ' ').join(map(html.escape,lines))
    page=f"""<!doctype html><meta charset=utf-8><meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline';script-src 'nonce-fit';img-src data:">
<style>
body{{margin:0;font:700 34px system-ui,sans-serif;background:radial-gradient(circle at 90% 130%,#ffffff35,transparent 40%),{a.color};color:white;display:flex;align-items:center;justify-content:space-between;height:{h}px;padding:0 64px;gap:35px}}
.brand{{width:272px;background:{'white' if a.light else 'transparent'};color:{'black' if a.light else 'white'};border-radius:16px;text-align:center}}
img{{display:block;object-fit:contain}}.logo{{width:100%;height:96px}}.photo{{width:220px;height:166px;border-radius:16px}}
strong{{font-size:55px;letter-spacing:-.02em}}span{{background:white;color:#162524;padding:18px 30px;border-radius:60px;font-size:29px}}
strong,span,b,.brand,.photo{{flex-shrink:0}}strong,span,b{{display:block;white-space:nowrap;line-height:1.2}}
@media(max-width:700px){{body{{display:block;padding:0}}.brand,strong,span,.photo{{position:absolute}}.brand{{left:24px;top:14px;width:169px}}.logo{{height:58px}}strong{{left:32px;bottom:28px;font-size:46px}}span{{right:24px;top:22px;font-size:23px;padding:10px 20px}}.photo{{right:20px;bottom:10px;width:152px;height:137px}}}}
</style><div class="brand">{logo}</div><strong>{title}</strong>{photo}<span>{html.escape(a.cta)} ↗</span>
<script nonce="fit">
function fit(tag,width){{
 const el=document.querySelector(tag);
 if(!el)return;
 let size=parseFloat(getComputedStyle(el).fontSize);
 while(el.scrollWidth>width && size>9) el.style.fontSize=(--size)+'px';
}}
fit('b',{169 if mobile else 272});
fit('span',{(305 if mobile else 245) if photo and a.detail else (385 if mobile else 330)});
fit('aside',{385 if mobile else 700});
fit('strong',{(378 if mobile else 705) if photo and a.detail else (420 if photo else 575) if mobile else (532 if photo else 795)});
</script>"""
    if photo and a.detail:
        if len(a.detail)>32:
            p.error('세부 문구는 32자 이내')
        style="""
        body{background:#fff2d8;color:var(--ink);font-weight:800;letter-spacing:-.02em}
        body:before,body:after{content:"";position:absolute;inset:0 auto 0 0;width:355px;background:conic-gradient(#ffd29c 25%,#ffdfb6 0 50%,#ffd29c 0 75%,#ffdfb6 0) 0 0/54px 54px;clip-path:ellipse(96% 135% at 0 45%)}
        body:after{left:auto;right:0;width:395px;background:var(--ink);clip-path:ellipse(97% 170% at 100% 50%)}
        .brand,strong,span,.photo,aside,i{position:absolute;z-index:1}
        .brand{right:70px;top:6px;width:245px;color:white}
        .logo{height:82px}
        .photo{left:60px;top:0;width:245px;height:191px;transform:rotate(-5deg)}
        strong{left:400px;top:74px;font-size:64px;letter-spacing:-.025em;word-spacing:.08em}
        aside{left:404px;top:32px;font-size:26px;color:#98410c}
        span{right:71px;top:96px;padding:12px 26px;font-size:26px;color:#142f2a;background:#ffcd60}
        i{font-style:normal;font-size:62px;right:410px;top:45px;color:#ff6725;transform:rotate(13deg)}
        @media(max-width:700px){
        body:before{width:220px;background-size:38px 38px}
        body:after,.brand{display:none}
        .photo{left:5px;top:30px;width:197px;height:167px}
        strong{left:230px;top:59px;font-size:43px;line-height:1.1}
        aside{left:232px;top:17px;font-size:22px}
        span{top:167px;left:230px;right:auto;font-size:21px;padding:8px 19px;background:var(--ink);color:white}
        i{right:22px;top:130px;font-size:46px}}
        """.replace('var(--ink)',a.color)
        detail=html.escape((a.name+' · ' if mobile else '')+a.detail)
        page=page.replace('</style>',style+'</style><aside>'+detail+'</aside><i>✦</i>')
    if a.studio:
        # Independent foreground and background allow the subject to break the top edge.
        page=page[:page.index('<style>')]+f"""<style>
:root{{--vui-space-2:8px;--vui-space-4:16px;--vui-space-6:24px;--vui-space-8:32px}}
body{{margin:0;font:700 58px/1.1 system-ui,sans-serif;letter-spacing:-.025em;color:white}}
body:before{{content:'';position:absolute;inset:28px 0 0;border-radius:14px;background:radial-gradient(ellipse 25% 140% at 8% 100%,#ffffff22,transparent),linear-gradient(115deg,transparent 53%,#0003),{a.color}}}
img,aside,strong,b{{position:absolute;object-fit:contain;white-space:nowrap}}
.photo{{left:var(--vui-space-8);top:var(--vui-space-2);width:168px;height:174px}}
.logo,b{{left:1200px;top:52px;width:330px;height:115px}}
b{{width:auto;line-height:115px}}
aside,strong{{left:calc(200px + var(--vui-space-8))}}
aside{{top:58px;font-size:25px;font-weight:500;letter-spacing:0;color:#ffe3ba}}
strong{{top:96px;font-size:58px;word-spacing:.045em}}
em{{font-style:normal;color:#ffbc61}}
@media(max-width:700px){{
body:before{{top:22px;border-radius:12px}}
.photo{{left:var(--vui-space-4);width:152px;height:188px;object-position:center}}
.logo,b{{left:auto;right:var(--vui-space-4);top:24px;width:160px;height:48px}}
b{{width:auto;line-height:48px;font-size:30px}}
aside,strong{{left:calc(168px + var(--vui-space-6))}}
aside{{top:80px;font-size:21px}}
strong{{top:112px;font-size:42px;line-height:1.2}}
}}
</style>{photo}{logo}<aside>{html.escape(a.detail)}</aside>
<strong>{html.escape(lines[0])}{('<br>' if mobile else ' ')+'<em>'+html.escape(lines[1])+'</em>' if len(lines)>1 else ''}</strong>
<script nonce="fit">
for(const tag of ['strong','aside','b']){{
 const e=document.querySelector(tag);if(!e)continue;
 let n=parseFloat(getComputedStyle(e).fontSize);
 while(e.scrollWidth>(tag==='b'?{160 if mobile else 330}:{424 if mobile else 936}) && n>9)e.style.fontSize=(--n)+'px';
}}
</script>"""
    if a.editorial:
        page=page[:page.index('<style>')]+f"""<style>
body{{margin:0;background:#fff5df;color:#162f46;font:700 24px system-ui,sans-serif;letter-spacing:-.035em}}
.photo{{position:absolute;right:0;width:410px;height:100%;object-fit:cover;object-position:50% 36%;clip-path:ellipse(100% 190% at 100% 50%)}}
main{{position:absolute;inset:0 430px 0 72px;display:flex;align-items:flex-start;justify-content:center;flex-direction:column;gap:8px;white-space:nowrap}}
b{{color:{a.color};font-weight:800}}b:before{{content:'✦';margin-right:8px}}
strong{{font-size:54px;line-height:1.12;letter-spacing:-.025em;word-spacing:.07em}}aside{{font-weight:500}}
span{{position:absolute;right:462px;top:66px;background:#162f46;color:white;border-radius:40px;padding:13px 26px}}
@media(max-width:700px){{.photo{{width:335px}}main{{inset:0 335px 0 26px;gap:14px}}b{{font-size:19px}}strong{{font-size:36px;line-height:1.15}}aside{{font-size:17px}}span{{display:none}}}}
</style>{photo}<main><b>{html.escape(a.name)}</b><strong>{title}</strong><aside>{html.escape(a.detail)}</aside></main><span>{html.escape(a.cta)} ↗</span>
<script nonce="fit">
for(const tag of ['strong','aside','b','span']){{
 const e=document.querySelector(tag);let n=parseFloat(getComputedStyle(e).fontSize);
 while(e.scrollWidth>(tag==='span'?230:{278 if mobile else 790}) && n>9)e.style.fontSize=(--n)+'px';
}}
</script>"""
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'banner.html'
        f.write_text(page,encoding='utf8')
        dest=(out/(kind+'.png')).resolve()
        subprocess.run([chrome,'--headless',*(['--default-background-color=00000000'] if a.studio else []),'--disable-background-networking','--no-first-run','--user-data-dir='+tmp+'/profile','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(dest),f.as_uri()],check=True,timeout=35,stderr=subprocess.PIPE)
        if struct.unpack('>II',dest.read_bytes()[16:24])!=(w,h):
            raise ValueError('wrong dimensions')
        print(dest,w,h)
(out/'copy.json').write_text(json.dumps(dict(brand=a.name,alt=a.name+' · '+' '.join(lines)+' '+(a.detail or ''),cta=a.cta,url=a.url,logo=a.logo,photo=a.photo),ensure_ascii=False,indent=2),encoding='utf8')
