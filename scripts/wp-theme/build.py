# Sinh giao diện WordPress (block theme Twenty Twenty-Five tùy biến) giống bản Astro.
# Xuất public/wxr/theme.json: {css, templates:{slug:content}, parts:{slug:content}}
import json, re, os
ROOT=os.path.dirname(os.path.abspath(__file__))+'/../..'
CATS=[('vu-tru','Vũ trụ','🪐','#3B4FD8',31),('khoa-hoc','Khoa học','🔬','#0A7EA4',23),('cong-nghe','Công nghệ','💡','#7A3FD0',27),
('sinh-hoc','Thế giới sinh vật','🦎','#2F8A3B',15),('suc-khoe','Sức khỏe','🫀','#D0344F',7),('lich-su','Lịch sử','🏺','#B8650B',19),
('trai-dat','Trái Đất','🌋','#E0552E',6),('kham-pha','Khám phá','🧭','#11867A',2)]
LOGO='<svg width="44" height="44" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#1D3FB0"/><path d="M32 28C26 23 18 22 12 23V46C18 45 26 46 32 50Z" fill="#fff"/><path d="M32 28C38 23 46 22 52 23V46C46 45 38 46 32 50Z" fill="#DCE4FF"/><path d="M32 7Q33.4 13.6 40 15Q33.4 16.4 32 23Q30.6 16.4 24 15Q30.6 13.6 32 7Z" fill="#F0502F"/></svg>'
def html(s): return f'<!-- wp:html -->\n{s}\n<!-- /wp:html -->'
def group(cls, inner, tag='div'):
    a=json.dumps({"tagName":tag,"className":cls,"layout":{"type":"default"}},ensure_ascii=False) if tag!='div' else json.dumps({"className":cls,"layout":{"type":"default"}},ensure_ascii=False)
    return f'<!-- wp:group {a} -->\n<{tag} class="wp-block-group {cls}">{inner}</{tag}>\n<!-- /wp:group -->'
FB='https://www.facebook.com/'; YT='https://www.youtube.com/'
header=html(f'''<header class="site-header">
<div class="topbar container"><span class="today"></span><span class="social"><a href="{FB}" rel="noopener" target="_blank">Facebook</a><a href="{YT}" rel="noopener" target="_blank">YouTube</a></span></div>
<div class="brand container"><a href="/" class="logo" aria-label="Bách Khoa Tri Thức – Trang chủ">{LOGO}<span class="wordmark"><strong>BÁCH KHOA</strong><small>TRI THỨC · MỖI NGÀY</small></span></a>
<form action="/" class="search" role="search"><input name="s" type="search" placeholder="Tìm kiến thức..." aria-label="Tìm kiếm"></form></div>
<nav class="catnav"><div class="container"><a href="/">Trang chủ</a>{''.join(f'<a href="/chuyen-muc/{s}/">{n}</a>' for s,n,i,c,_ in CATS)}</div></nav>
</header>
<script>(function(){{var d=new Date().toLocaleDateString('vi-VN',{{weekday:'long',day:'2-digit',month:'2-digit',year:'numeric'}});document.querySelectorAll('.today').forEach(function(e){{e.textContent=d}});var p=location.pathname;document.querySelectorAll('.catnav a').forEach(function(a){{var h=a.getAttribute('href');if(h==='/'?p==='/':p.indexOf(h)===0)a.classList.add('active')}});var cats=document.body.className.match(/category-([a-z-]+)/);}})();</script>''')
footer=html(f'''<footer class="site-footer"><div class="container footer-grid"><div>
<p class="footer-logo">{LOGO.replace('width="44" height="44"','width="40" height="40"')}<span class="wordmark"><strong>BÁCH KHOA</strong><small>TRI THỨC · MỖI NGÀY</small></span></p>
<p>Kiến thức khoa học mỗi ngày: vũ trụ, sinh vật, lịch sử, công nghệ và những câu hỏi "vì sao" thú vị, viết dễ hiểu cho mọi người.</p>
<p><a href="/feed/">RSS</a> · <a href="{FB}">Facebook</a> · <a href="{YT}">YouTube</a></p></div>
<div><h3>Chuyên mục</h3><ul class="footer-cats">{''.join(f'<li><a href="/chuyen-muc/{s}/">{i} {n}</a></li>' for s,n,i,c,_ in CATS)}</ul></div></div>
<p class="container copy">© 2026 Bách Khoa Tri Thức. Nội dung chỉ mang tính tham khảo. Ảnh minh họa thuộc về tác giả, ghi nguồn và giấy phép dưới mỗi ảnh.</p></footer>''')
def card(variant='default'):
    img='' if variant=='compact' else '<!-- wp:post-featured-image {"isLink":true,"aspectRatio":"16/9","className":"cover"} /-->\n'
    exc='' if variant=='compact' else '<!-- wp:post-excerpt {"moreText":"","excerptLength":40} /-->\n'
    body=f'<!-- wp:post-terms {{"term":"category","className":"cat-label"}} /-->\n<!-- wp:post-title {{"level":3,"isLink":true}} /-->\n{exc}<!-- wp:post-date /-->'
    return group(f'card card-{variant}', img+group('card-body', body), 'article')
def query(qid, per, offset=0, variant='default', cls='grid', cat=None, inherit=False, sticky='', pager=False):
    q={"perPage":per,"pages":0,"offset":offset,"postType":"post","order":"desc","orderBy":"date","inherit":inherit,"sticky":sticky}
    if cat: q["taxQuery"]={"category":[cat]}
    a=json.dumps({"queryId":qid,"query":q},ensure_ascii=False)
    pg=('\n<!-- wp:query-pagination {"paginationArrow":"none","className":"pager","layout":{"type":"flex","justifyContent":"space-between"}} -->\n<!-- wp:query-pagination-previous {"label":"← Mới hơn"} /-->\n<!-- wp:query-pagination-numbers /-->\n<!-- wp:query-pagination-next {"label":"Cũ hơn →"} /-->\n<!-- /wp:query-pagination -->') if pager else ''
    return f'<!-- wp:query {a} -->\n<div class="wp-block-query"><!-- wp:post-template {json.dumps({"className":cls,"layout":{"type":"default"}})} -->\n{card(variant)}\n<!-- /wp:post-template -->\n<!-- wp:query-no-results --><!-- wp:paragraph {{"className":"empty"}} --><p class="empty">Chưa có bài viết.</p><!-- /wp:paragraph --><!-- /wp:query-no-results -->{pg}</div>\n<!-- /wp:query -->'
def page(inner): return '<!-- wp:template-part {"slug":"header","theme":"twentytwentyfive"} /-->\n'+group('container site-main', inner, 'main')+'\n<!-- wp:template-part {"slug":"footer","theme":"twentytwentyfive"} /-->'
def st(t, c=None, more=None):
    style=f' style="--c:{c}"' if c else ''
    m=f'<a class="more" href="{more}">Xem tất cả →</a>' if more else ''
    return html(f'<h2 class="section-title"{style}>{t}{m}</h2>')
home=page(
  group('hero-grid', query(1,1,0,'hero','hero-list',sticky='only') + group('side-list', st('Mới cập nhật')+query(2,4,0,'compact','compact-list',sticky='exclude'))) +
  group('sec', st('Kiến thức mỗi ngày')+query(3,12,4,'default','grid',sticky='exclude')) +
  ''.join(group('cat-block', st(f'<a href="/chuyen-muc/{s}/">{i} {n}</a>', c, f'/chuyen-muc/{s}/')+query(10+k,3,0,'default','grid',cid)) for k,(s,n,i,c,cid) in enumerate(CATS)))
archive=page(group('page-head','<!-- wp:query-title {"type":"archive","showPrefix":false} /-->\n<!-- wp:term-description /-->')+query(1,12,0,'default','grid',inherit=True,pager=True))
search=page(group('page-head','<!-- wp:query-title {"type":"search"} /-->')+query(1,12,0,'default','grid',inherit=True,pager=True))
single=page(group('article-layout',
  group('article',
    group('crumbs','<!-- wp:html --><a href="/">Trang chủ</a> ›<!-- /wp:html -->\n<!-- wp:post-terms {"term":"category"} /-->')+
    '<!-- wp:post-title {"level":1} /-->\n'+
    group('meta','<!-- wp:paragraph --><p>Ban biên tập ·</p><!-- /wp:paragraph -->\n<!-- wp:post-date /-->')+
    '<!-- wp:post-excerpt {"className":"lead","moreText":""} /-->\n'+
    '<!-- wp:post-featured-image {"aspectRatio":"16/9","className":"photo"} /-->\n'+
    '<!-- wp:post-content {"className":"prose","layout":{"type":"default"}} /-->\n'+
    '<!-- wp:post-terms {"term":"post_tag","prefix":"","separator":" ","className":"tags"} /-->\n'+
    html('<div class="share"><span>Chia sẻ:</span><a class="fb" target="_blank" rel="noopener">Facebook</a><a class="zl" target="_blank" rel="noopener">Zalo</a><button type="button" class="cp">Sao chép liên kết</button></div><script>(function(){var u=encodeURIComponent(location.href.split("#")[0]);document.querySelectorAll(".share").forEach(function(s){s.querySelector(".fb").href="https://www.facebook.com/sharer/sharer.php?u="+u;s.querySelector(".zl").href="https://zalo.me/share?url="+u;var b=s.querySelector(".cp");b.onclick=function(){navigator.clipboard.writeText(decodeURIComponent(u));b.textContent="Đã sao chép ✓"}})})();</script>'),
  'article') +
  group('article-side', st('Mới nhất')+query(2,6,0,'compact','compact-list')), ))
page404=page(group('page-head', html('<h1>Không tìm thấy trang</h1><p>Trang bạn tìm không tồn tại. <a href="/">Về trang chủ</a></p>')))
css=open(ROOT+'/src/styles/global.css').read()
css+='\n'+''.join(f'.cat-label a[href*="/chuyen-muc/{s}/"],.crumbs .wp-block-post-terms a[href*="/chuyen-muc/{s}/"]{{color:{c}}}' for s,n,i,c,_ in CATS)
css+=open(os.path.dirname(os.path.abspath(__file__))+'/wp.css').read()
json.dump({"css":css,"templates":{"home":home,"index":home,"archive":archive,"search":search,"single":single,"404":page404},"parts":{"header":header,"footer":footer}},open(ROOT+'/public/wxr/theme.json','w'),ensure_ascii=False)
print(len(css), len(home))
