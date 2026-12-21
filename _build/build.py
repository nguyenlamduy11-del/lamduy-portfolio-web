import json,html,re,sys
sys.path.insert(0,'.')
from projects import *
from dedupe import dedupe
for _p in F+O:
    _n=len(_p['items']); _p['items']=dedupe(_p['items'])
    if _n!=len(_p['items']): print(_p['slug'],_n,'->',len(_p['items']))
S="../site"; EMAIL="lvmduy@gmail.com"
M=lambda i:json.load(open(f"{S}/media/{i}.json"))
e=html.escape
# từ ghép không được tách đôi khi xuống dòng
GHEP=('chiến dịch|chuyển động|thương hiệu|ăn uống|bán lẻ|đồng bộ|điểm chạm|điểm bán|sản phẩm|thức uống|mạng xã hội|mùa vụ|lễ hội|trung thu|đại lý|chương trình|khuyến mãi|'
 'hình ảnh|hệ thống|nhận diện|mục tiêu|cửa hàng|mặt tiền|quà tặng|quà tết|bao bì|in ấn|sự kiện|thiết kế|đồ hoạ|video ngắn|dự án|tiêu biểu|khai trương|thương mại|điện tử|cold brew|milano coffee|milano day|nước ocany|coffee social|'
 'bài đăng|vòng quay|may mắn|ấn phẩm|triển khai|ý tưởng|hạng mục|khách hàng|kinh doanh|quảng cáo|bộ sưu tập|thị giác|truyền thông|bệnh viện|thẩm mỹ|phối cảnh|nhất quán|'
 'bố cục|thông tin|ưu đãi|người xem|mua sắm|trưng bày|xuyên suốt|phục vụ|nổi bật|đáng xem|cùng làm|hình chủ đạo|chủ đạo|linh hoạt|nội dung|giai đoạn|trải nghiệm|không khí|'
 'sân vận động|cổ động viên|lịch thi đấu|trung tâm|số lượng|bán hàng|ghi nhớ|trang trí|quen thuộc|truyền thống|hiện đại|trao tặng|ra mắt|mùa hè|năm làm|trang này')
import re as _re
_G=_re.compile('(?<![\\w])('+GHEP+')(?![\\w])',_re.I)
def glue(s,vi=True):
    nb='\u00a0'
    if ' · ' in s: return ' · '.join(x.replace(' ',nb) if len(x)<=14 else glue(x,vi) for x in s.split(' · ')).replace(' · ',nb+'· ')
    if vi: s=_G.sub(lambda m:m.group(1).replace(' ',nb),s)
    w=s.split(' ')
    if len(s)>40 and len(w)>3 and len(w[-2])+len(w[-1])<=18: s=' '.join(w[:-2])+' '+w[-2]+nb+w[-1]
    return s
def t(vi,en,tag='span',cls=''):
    vi,en=glue(vi),glue(en,False)
    c=f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-l="vi" lang="vi">{e(vi)}</{tag}><{tag}{c} data-l="en" lang="en">{e(en)}</{tag}>'
ALL=F+O; NAMES=dict(GROUPS)
def words(s):
    out=[];i=0
    for part in re.split(r'(\[[^\]]+\])',s):
        hl=part.startswith('[')
        for w in ([part[1:-1]] if hl else [x for x in part.split(' ') if x]):
            out.append(f'<span class="w{" hl" if hl else ""}" style="--i:{i}">{e(w)}</span>');i+=1
    return ' '.join(out).replace('</span> <span class="w" style="--i:%d">,'%0,'</span><span>,')
VER=int(__import__("time").time())
def page(path,title,body,cur=''):
    up='../' if '/' in path else ''
    link=lambda h,vi,en,k:f'<a href="{up}{h}"{" aria-current=\"page\"" if cur==k else ""}>{t(vi,en)}</a>'
    cols='<i></i>'*12
    doc=f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Portfolio Nguyễn Lâm Duy, thiết kế đồ hoạ và motion cho F&amp;B, bán lẻ.">
<script>var r=document.documentElement;r.classList.add('js');try{{r.lang=localStorage.getItem('lang')||'vi'}}catch(x){{}}try{{var m=localStorage.getItem('motion')}}catch(x){{}}if(m==='off'||(m!=='on'&&matchMedia('(prefers-reduced-motion: reduce)').matches))r.classList.add('calm')</script>
<link rel="icon" href="{up}assets/icon.svg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Space+Mono:wght@400;700&display=swap">
<link rel="stylesheet" href="{up}assets/style.css?v={VER}"></head><body>
<a class="skip" href="#main">{t('Tới nội dung','Skip to content')}</a>
<div class="guides" aria-hidden="true"><div class="grid">{cols}</div></div>
<header><div class="wrap bar"><a class="logo" href="{up}index.html"><b>LD</b><span>Lâm Duy</span></a><span class="clock" id="clock"></span>
<nav>{link('tat-ca.html','Dự án','Work','work')}{link('gioi-thieu.html','Giới thiệu','About','about')}<a href="#lien-he">{t('Liên hệ','Contact')}</a><button id="lang" type="button">EN</button></nav></div></header>
<main id="main">{body}</main>
<footer id="lien-he"><div class="wrap"><h2>{t('Cùng làm gì đó đáng xem.','Let’s make something worth seeing.')}</h2>
<p class="lead">{t('Nhận thiết kế chiến dịch, social, POSM và video ngắn.','Open for campaign, social, POS and short video work.')}</p>
<div class="actions"><a class="btn main" href="mailto:{EMAIL}">{EMAIL}</a>
<a class="btn dark" href="{up}cv/Lam-Duy-CV-VI.pdf" data-l="vi" download>Tải CV</a><a class="btn dark" href="{up}cv/Lam-Duy-CV-EN.pdf" data-l="en" download>Download CV</a></div>
<p class="label">© 2026 Nguyễn Lâm Duy</p><button type="button" class="chip motion" id="motion"></button></div></footer>
<script src="{up}assets/main.js?v={VER}"></script></body></html>'''
    open(f"{S}/{path}",'w').write(doc)
def yt_thumb(c): return f"https://i.ytimg.com/vi/{c[3:]}/maxresdefault.jpg"
def frame(i,up,alt,big=False):
    if isinstance(i,str):
        return f'<div class="frame"><img class="art" src="{yt_thumb(i)}" alt="{e(alt)}" width="1280" height="720" loading="lazy"></div>'
    m=M(i); src=f"{up}media/{i}{'' if big and not m['v'] else '-s'}.webp"
    return f'<div class="frame"><img class="art" src="{src}" alt="{e(alt)}" width="{m["w"]}" height="{m["h"]}" loading="lazy"></div>'
def card(p,n):
    return f'''<a class="card rv" href="du-an/{p['slug']}.html">{frame(p['cover'],'',p['title'][0],True)}
<div class="row"><h3>{t(*p['title'])}<sup>0{n}</sup></h3><span class="label">{e(p.get('year',''))}</span></div>
<p class="label">{e(p['client'])} · {t(*p['tags'])}</p></a>'''
def tile(p):
    return f'''<a class="tile rv" data-g="{p.get('group','top')}" href="du-an/{p['slug']}.html">{frame(p['cover'],'',p['title'][0])}<strong>{t(*p['title'])}</strong><span class="label">{e(p['client'])}</span></a>'''
rects=''.join(f'<rect x="{200-160+i*6}" y="{200-160+i*6}" width="{320-i*12}" height="{320-i*12}"/>' for i in range(18))
# trang chủ
lists=''; n=len(F)
for g,(vi,en) in GROUPS:
    rows=''
    for p in [p for p in O if p['group']==g]:
        n+=1
        rows+=f'<a class="rv" href="du-an/{p["slug"]}.html" data-img="{yt_thumb(p["cover"]) if isinstance(p["cover"],str) else "media/%s-s.webp"%p["cover"]}"><em>{n:02d}</em><span>{t(*p["title"])}</span><small class="label">{e(p["client"])}</small></a>'
    lists+=f'<div class="col"><h3>{t(vi,en)}</h3>{rows}</div>'
home=f'''<div class="wrap"><p class="label kicker">{t('Nguyễn Lâm Duy · Graphic & motion designer','Nguyễn Lâm Duy · Graphic & motion designer')}</p>
<div class="reel first"><video data-auto muted loop playsinline preload="metadata" poster="media/reel.jpg?v={VER}" src="media/reel.mp4?v={VER}" aria-label="Video giới thiệu"></video></div>
<div class="hero grid"><h1 data-l="vi" lang="vi" class="words">{words(glue('Mình thiết kế [chiến dịch] và chuyển động cho thương hiệu ăn uống, bán lẻ.').replace(',\u00a0bán',', bán'))}</h1>
<h1 data-l="en" lang="en" class="words">{words(glue('I design [campaigns] and motion for food, drink and retail brands.',False))}</h1>
<p>{t('Từ key visual, bao bì, POSM đến video ngắn: một ý tưởng, đồng bộ mọi điểm chạm.','From key visuals, packaging and POS to short videos: one idea, consistent everywhere.')}</p>
<div class="actions all"><a class="btn main" href="#tieu-bieu">{t('Xem dự án','See the work')}</a><a class="btn" href="tat-ca.html">{t(f'Tất cả {len(ALL)} dự án',f'All {len(ALL)} projects')}</a></div></div>
<section id="tieu-bieu"><div class="head grid"><h2>{t('Dự án tiêu biểu','Featured work')}</h2></div><div class="grid work masonry">{''.join(card(p,i+1) for i,p in enumerate(F))}</div></section>
<section class="stats grid rv"><div class="stat"><b data-n="5">5</b><span class="label">{t('năm làm thiết kế','years designing')}</span></div>
<div class="stat"><b data-n="{len(ALL)}">{len(ALL)}</b><span class="label">{t('dự án trên trang này','projects on this site')}</span></div>
<svg class="art3d rv" id="spin" viewBox="0 0 400 400" fill="none" stroke="currentColor" stroke-opacity=".45" aria-hidden="true">{rects}</svg></section>
<section><div class="head grid"><h2>{t('Và còn nữa','More work')}</h2><p>{t('Chọn một dự án để xem đủ hình.','Pick a project to see the full set.')}</p></div><div class="grid list">{lists}</div></section></div>
<img class="peek" alt="" aria-hidden="true" src="media/{O[0]['cover']}-s.webp">'''
page('index.html','Lâm Duy | Graphic & Motion Designer',home)
chips=''.join(f'<button type="button" class="chip" data-f="{k}" aria-pressed="false">{t(*v)}</button>' for k,v in [('all',('Tất cả','All')),('top',('Tiêu biểu','Featured'))]+GROUPS)
page('tat-ca.html','Tất cả dự án | Lâm Duy',f'''<div class="wrap"><div class="hero"><h1>{t('Tất cả dự án','All work')}</h1></div>
<div class="filters">{chips}</div><div class="grid tiles masonry">{''.join(tile(p) for p in ALL)}</div></div>''','work')
CU=json.load(open('cu.json'))
from cu_en import EN,TITLE
def metaline(k,v):
    vi={'Company/Client':'Khách hàng','Company':'Công ty','Client':'Khách hàng','Year':'Năm','Role':'Vai trò','Scope':'Hạng mục'}[k]
    en={'Year':'Year','Role':'Role','Scope':'Scope'}.get(k,k)
    return f'<p class="om"><b>{t(vi,en)}:</b> {e(v)}</p>'
def block(b,p):
    if b[0]=='h': return f'<h2>{t(b[1],EN.get(b[1],b[1]))}</h2>'
    if b[0]=='p': return f'<p>{t(b[1],EN.get(b[1],b[1]))}</p>'
    if b[0]=='meta': return metaline(b[1],b[2])
    if b[0]=='yt': return f'<figure class="shot yt{" doc" if b[2] else ""}"><iframe src="https://www.youtube-nocookie.com/embed/{b[1]}?rel=0" title="{e(p["title"][0])}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></figure>'
    i,w,h=b[1:]; m=json.load(open(f'../site/media/{i}.json')); r=f' style="aspect-ratio:{w}/{h}"'
    if m['v']: return f'<figure class="shot fix"{r}><video data-auto muted loop playsinline preload="none" poster="../media/{i}-s.webp" src="../media/{i}.mp4" aria-label="{e(p["title"][0])}"></video></figure>'
    return f'<figure class="shot fix"{r}><button type="button" data-zoom="../media/{i}.webp" aria-label="Phóng to ảnh"><img src="../media/{i}{"-s" if w<400 else ""}.webp" alt="{e(p["title"][0])}" loading="lazy"></button></figure>'
def old_page(p):
    out=''
    for row in CU[p['slug']]:
        cols=''.join(f'<div class="oc" style="--c:{c};--n:{n}">{"".join(block(b,p) for b in bl)}</div>' for c,n,bl in row['cols'])
        more=f'<p class="more"><a class="btn" href="{row["more"]}" target="_blank" rel="noopener">{t("Xem thêm","See more")}</a></p>' if row['more'] else ''
        out+=f'<div class="grid orow">{cols}</div>{more}'
    return out
for k,p in enumerate(ALL):
    title=p['title']; shots=''
    for i in p['items']:
        m=M(i); mock=f'<span class="tag">mockup</span>' if i in MOCK else ''
        if m['v']:
            shots+=f'<figure class="shot"><video data-auto controls muted loop playsinline preload="none" poster="../media/{i}-s.webp" src="../media/{i}.mp4" aria-label="{e(title[0])}" width="{m["w"]}" height="{m["h"]}"></video>{mock}</figure>'
        else:
            shots+=f'<figure class="shot"><button type="button" data-full="../media/{i}.webp"><img src="../media/{i}-s.webp" alt="{e(title[0])}, hình {p["items"].index(i)+1}" width="{m["w"]}" height="{m["h"]}" loading="lazy"></button>{mock}</figure>'
    for vid,doc,ten in p.get('yt',[]):
        shots+=f'<figure class="shot yt{" doc" if doc else ""}"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{e(ten)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></figure>'
    wide=' wide' if not p['items'] else ''
    g=NAMES.get(p.get('group'),('Tiêu biểu','Featured'))
    meta=[(('Khách hàng','Client'),e(p['client'])),(('Nhóm','Category'),t(*g))]
    if p.get('year'): meta.append((('Năm','Year'),p['year']))
    if 'role' in p: meta.append((('Vai trò','Role'),t(*p['role'])))
    metah=''.join(f'<div><p class="label">{t(*a)}</p><p>{b}</p></div>' for a,b in meta)
    lead=p.get('tags') or (p['desc'] if 'about' not in p else None)
    intro=f'<p class="lead">{t(*lead)}</p>' if lead else ''
    parts=[(h,p[key]) for key,h in [('about',('Tổng quan','Overview')),('idea',('Ý tưởng thiết kế','The idea')),('goal',('Mục tiêu','Goal')),('scope',('Hạng mục','Deliverables'))] if key in p]
    story=('<div class="grid story">'+''.join(f'<div class="rv"><h2>{t(*h)}</h2><p>{t(*v)}</p></div>' for h,v in parts)+'</div>') if parts else ''
    nx=ALL[(k+1)%len(ALL)]
    body=f'<h1>{t(*title)}</h1>{intro}<div class="grid meta">{metah}</div>{story}<div class="gallery{wide}">{shots}</div>'
    if CU.get(p['slug']):
        vi,en=TITLE.get(p['slug'],([title[0]],[title[1]]))
        lines=lambda a:''.join(f'<span class="ln">{e(x)}</span>' for x in a)
        body=f'<h1 class="otitle" data-l="vi" lang="vi">{lines(vi)}</h1><h1 class="otitle" data-l="en" lang="en">{lines(en)}</h1>'+old_page(p)
        if p['slug'] not in TITLE and any(b[0]=='h' for r in CU[p['slug']] for c in r['cols'] for b in c[2]):
            body=f'<h1 class="sr">{t(*title)}</h1><div class="own">'+old_page(p)+'</div>'
    page(f"du-an/{p['slug']}.html",f"{title[0]} | Lâm Duy",f'''<div class="wrap"><div class="hero"><a class="chip" href="../tat-ca.html">{t('← Tất cả dự án','← All work')}</a>{body}</div>
<a class="next" href="{nx['slug']}.html"><span class="label">{t('Dự án tiếp theo','Next project')}</span><h2>{t(*nx['title'])} →</h2></a></div>
<dialog aria-label="Xem hình lớn"><img alt="" src="data:,"><div class="ctl"><button type="button" class="chip" data-prev>←</button><button type="button" class="chip" data-close>{t('Đóng','Close')}</button><button type="button" class="chip" data-next>→</button></div></dialog>''','work')
jobs=[("Freelance Designer","2025 - nay","2025 - now",["Tứ Trà Signature, BV Tai Mũi Họng Sài Gòn, SIBC Clinic, Vi Na Đại Việt"],["Tu Tra Signature, Saigon ENT Hospital, SIBC Clinic, Vi Na Dai Viet"]),
("Milano Coffee · Chuyên viên thiết kế","2023 - 08/2024","2023 - Aug 2024",["Phụ trách hình ảnh kênh thương mại điện tử và hệ thống bán hàng","Lên ý tưởng và cùng đối tác triển khai chiến dịch theo mùa"],["Owned visuals for e-commerce and the sales network","Concepted and delivered seasonal campaigns with partners"]),
("Milano Coffee · Nhân viên thiết kế","09/2020 - 2022","Sep 2020 - 2022",["Ấn phẩm online và offline, quay dựng video","Chụp ảnh sản phẩm, lên concept buổi chụp ra mắt"],["Online and offline materials, video shooting and editing","Product photography and launch shoot concepts"]),
("Bánh mì Má Hải · Thiết kế đồ hoạ","07/2019 - 05/2020","Jul 2019 - May 2020",["Hình ảnh, video cho fanpage và website; POSM"],["Social and web visuals, video and POS"])]
cv=''
for name,a,b,vi,en in jobs:
    cv+=f'<article class="rv"><p class="label">{t(a,b)}</p><h3>{t(name,name.replace("Chuyên viên thiết kế","Design Specialist").replace("Nhân viên thiết kế","Graphic Designer").replace("Bánh mì Má Hải · Thiết kế đồ hoạ","Ma Hai Banh Mi · Graphic Designer").replace("Thiết kế đồ hoạ","Graphic Designer"))}</h3><ul data-l="vi">{"".join(f"<li>{e(x)}</li>" for x in vi)}</ul><ul data-l="en" lang="en">{"".join(f"<li>{e(x)}</li>" for x in en)}</ul></article>'
skills=[("Kỹ năng","Skills",t('Thiết kế đồ hoạ 2D, dựng video, motion 2D, chụp ảnh sản phẩm','2D graphic design, video editing, 2D motion, product photography')),
("Phần mềm","Tools","Photoshop, Illustrator, After Effects, Premiere Pro, InDesign, Lightroom"),
("Học vấn","Education",t('Keyframe Multimedia School (2019-2020), Redcat Academy (2019), Đại học Tôn Đức Thắng','Keyframe Multimedia School (2019-2020), Redcat Academy (2019), Ton Duc Thang University')),
("Khách hàng","Clients","Lipton, Uriage, Bibigo, Thong Thả cà phê, Nông Sản Giọt Nắng, Clover Ads")]
sk=''.join(f'<article class="rv fact"><p class="label">{t(a,b)}</p><p>{c}</p></article>' for a,b,c in skills)
page('gioi-thieu.html','Giới thiệu | Lâm Duy',f'''<div class="wrap"><div class="hero grid"><h1>{t('Xin chào, mình là Duy.','Hi, I’m Duy.')}</h1>
<p>{t('5 năm thiết kế đồ hoạ cho ngành F&B và bán lẻ. Mình làm từ quảng cáo, thương mại điện tử đến dựng video và animation 2D, và đề cao thiết kế phục vụ đúng mục tiêu kinh doanh.','Five years of graphic design for food, drink and retail. From ads and e-commerce to video and 2D animation, with design that serves the business goal.')}</p></div>
<div class="grid cv">{cv}{sk}</div></div>''','about')
print(len(ALL),'dự án')
