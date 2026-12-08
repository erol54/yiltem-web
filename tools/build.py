# -*- coding: utf-8 -*-
"""Yıltem Telekom sitesini üretir: Türkçe kökte, İngilizce /en/ altında.
Çalıştırma: python3 tools/build.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE = '+90 262 325 15 50'
PHONE_HREF = 'tel:+902623251550'
FAX = '+90 262 325 15 52'
MAIL = 'info@yiltemtelekom.com'
ADDRESS = 'Alikahya Fatih Mah. Seymen Cad. Muhabbet Sk. Birlik İş Merkezi A1 Giriş Kat:2 No:2, 41310 İzmit / Kocaeli'
FB = 'https://www.facebook.com/yiltemtelekom/'
IG = 'https://www.instagram.com/yiltemtelekom/'

L = 'tr'  # geçerli dil


LANGS = ('tr', 'en', 'de')
BASE = {'tr': '/', 'en': '/en/', 'de': '/de/'}
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'de.json'), encoding='utf-8') as f:
        DE = json.load(f)
except FileNotFoundError:
    DE = {}
MISSING = set()


def T(tr, en, de=None):
    if L == 'tr':
        return tr
    if L == 'en':
        return en
    if isinstance(en, list):
        return [T(a, b) for a, b in zip(tr, en)]
    if de is not None:
        return de
    if en in DE:
        return DE[en]
    MISSING.add(en)
    return en


def P(page, lang=None):
    """Sayfa adresi (varsayılan: geçerli dil)."""
    base = BASE[lang or L]
    if page in ('', 'index.html'):
        return base
    return base + page


# ---------------------------------------------------------------- ikonlar
def svg(path, size=24, sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


I = {
    'map': '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>',
    'pole': '<path d="M12 3v18M7 6h10M8 10h8"/><path d="M3 21h18"/><path d="M7 6c-2 3-2 6 0 9M17 6c2 3 2 6 0 9"/>',
    'swap': '<path d="M4 7h13l-3-3M20 17H7l3 3"/>',
    'signal': '<circle cx="12" cy="12" r="2"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/>',
    'home': '<path d="M3 11 12 4l9 7v9H3z"/><path d="M9 20v-5h6v5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    'drill': '<path d="M3 7h18"/><path d="M4 15h11l3-2-3-2H4z"/>',
    'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.8-.6-.6-2.8z"/>',
    'building': '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M10 21v-4h4v4"/>',
    'pulse': '<path d="M3 12h4l2-6 4 12 2-6h6"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    'pin': '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    'fax': '<rect x="6" y="2" width="12" height="7"/><rect x="3" y="9" width="18" height="10" rx="2"/><path d="M7 19v3h10v-3"/>',
    'down': '<path d="m6 9 6 6 6-6"/>',
    'left': '<path d="m15 18-6-6 6-6"/>',
    'right': '<path d="m9 18 6-6-6-6"/>',
    'book': '<path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2zM22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>',
    'download': '<path d="M12 3v12m0 0-4-4m4 4 4-4M4 21h16"/>',
    'expand': '<path d="M3 9V3h6M21 9V3h-6M3 15v6h6M21 15v6h-6"/>',
    'medal': '<circle cx="12" cy="9" r="5"/><path d="m9 13.5-1.5 7.5 4.5-2.5 4.5 2.5L15 13.5"/>',
}
FB_ICON = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.6-.6z"/></svg>'
IG_ICON = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'


# ---------------------------------------------------------------- içerik
def services():
    return [
        ('planlama', 'map', T('Planlama, Tasarım ve Geçiş Hakları', 'Planning, Design and Rights of Way'),
         T('Keşif, planlama ve tasarım ile ilgili kurum, kuruluş ve kişilerle protokollerin imzalanması.',
           'Survey, planning and design, and signing protocols with the relevant institutions, organisations and individuals.')),
        ('yeralti-havai', 'pole', T('Yeraltı ve Havai Fiber Optik Kablo Tesisi', 'Underground and Overhead Fiber Optic Cable Plant'),
         T('Kalite tescilli kablo ve ekipmanların, iletim merkezi uç noktalarına makara numarasıyla planlanarak döşenmesi.',
           'Laying quality-certified cables and equipment to transmission centre end points, planned reel by reel.')),
        ('revizyon', 'swap', T('Altyapı Revizyon ve Yer Değiştirme', 'Infrastructure Revision and Relocation'),
         T('Güzergâhın resmi ya da özel kurum ve kişilerin çalışmalarından etkilenmemesi için kalıcı güzergâh belirlenir, protokolle yeni güzergâh oluşturulur.',
           'To keep a route clear of third-party works by public or private bodies, a permanent route is agreed and a new route is built under protocol.')),
        ('sinyalizasyon', 'signal', T('Fiber Optik, Sinyalizasyon ve İletim', 'Fiber Optics, Signalling and Transmission'),
         T('Yakın veya uzak iletişim sistemlerinin altyapısına, kapasitesine ve iletim mesafelerine uygun aktif ve pasif ekipmanların kurulması.',
           'Installing active and passive equipment suited to the infrastructure, capacity and transmission distance of short- and long-range systems.')),
        ('son-kullanici', 'home', T('Son Kullanıcı Fiber Optik Kablo Tesisi', 'End-User Fiber Optic Cable Plant'),
         T('Fiber kabloyu son kullanıcıya kadar ulaştırıyor, bağlantıyı kurup devreye alıyoruz.',
           'We bring fiber cable all the way to the end user, then connect and commission the line.')),
        ('survey', 'search', T('Site Kiralama, Survey ve Keşif', 'Site Rental, Survey and Reconnaissance'),
         T('Uzman personelle en uygun hattın belirlenmesi ve tüm geçiş izinlerinin planlanması.',
           'Determining the most suitable route with expert staff and planning every permit along it.')),
        ('yatay-sondaj', 'drill', T('Özel Geçiş (Yatay Sondaj)', 'Special Crossings (Horizontal Drilling)'),
         T('Nehir, dere, otoyol, demiryolu, köprü ve menfez gibi özel imalat gerektiren geçişler; survey raporu hazırlanarak 110 mm PN-16 HDPE-100 boru ile yapılır.',
           'Crossings under rivers, streams, motorways, railways, bridges and culverts, built with 110 mm PN-16 HDPE-100 pipe after a survey report.')),
        ('bakim', 'wrench', T('Bakım ve Onarım', 'Maintenance and Repair'),
         T('Uzman teknik kadroyla güzergâh ve ekipmanların düzenli bakım ve onarımı; üçüncü şahıs çalışmalarından korunması ve şartnamelere uygun çalışması.',
           'Regular maintenance and repair by expert technical staff, protecting routes and equipment from third-party works and keeping them within specification.')),
        ('ftth', 'building', T('FTTH Projeleri', 'FTTH Projects'),
         T('Protokol, keşif, kazı, bina içi imalat, ek ve sonlandırmayı kapsayan organizasyon şemasına uygun üretim ve hasarsızlık raporunun müşteriye teslimi.',
           'Production in line with an organisation chart covering protocol, survey, excavation, in-building work, splicing and termination, with a no-damage report delivered to the client.')),
        ('ek-otdr', 'pulse', T('Fiber Optik Kablo Ek, Sonlandırma ve OTDR Test', 'Fiber Optic Splicing, Termination and OTDR Testing'),
         T('Ek ve sonlandırma işlemlerini yapıyor, OTDR testleriyle hattın performansını ölçüp raporluyoruz.',
           'We splice and terminate fiber cables and verify line performance with OTDR tests and reports.')),
    ]


def criteria():
    return [
        ('surec', T('Süreçlerimiz', 'Our Processes'), T('Entegre ve etkin süreç takibi ve raporlamaları', 'Integrated, effective process tracking and reporting')),
        ('hiz', T('Hızımız', 'Our Speed'), T('Tecrübeli ve kilit noktalardaki network ağımız ile hızlı ilerleme', 'Rapid progress through our experienced network at key locations')),
        ('uzman', T('Uzmanlığımız', 'Our Expertise'), T('Uzman, tecrübeli ve kıdemli kadro yapısı', 'An expert, experienced and senior team')),
    ]


def values():
    return [
        (T('Ekibiz', 'We Are a Team'), T('Gerek kendi bölgemiz ve ekibimiz gerekse diğer bölge ve ekipler için her koşulda yardıma koşarız.', 'We help out in every situation, for our own region and team as well as for others.')),
        (T('Güveniliriz', 'We Are Reliable'), T('İşinde uzman, sözünü tutan, iyi niyetli ve sonuç alan bir ekibiz.', 'We are an expert, well-meaning team that keeps its word and gets results.')),
        (T('Çözüm Odaklıyız', 'We Are Solution-Oriented'), T('Farklı koşullar ortaya çıktığında çözüme odaklanır, uygun kararlar ve hızlı aksiyonlar alırız.', 'When conditions change, we focus on the solution and take sound decisions and quick action.')),
        (T('Disiplinliyiz', 'We Are Disciplined'), T('İş sağlığımızı, güvenliğimizi ve uzmanlığımızı güvence altına alan her kuralı taviz vermeden uygularız.', 'We apply every rule that safeguards our health, safety and expertise, without compromise.')),
    ]


def history():
    return [
        ('1985', 'Türk Telekom', T('Türk Telekom için altyapı ve kablolama çalışmalarına başladık.', 'We started infrastructure and cabling work for Türk Telekom.')),
        ('2000', T('Fiber Optik', 'Fiber Optics'), T('Fiber optik kablo döşemeye başladık.', 'We started laying fiber optic cable.')),
        ('2009', 'Superonline', T('Superonline projeleri başladı.', 'Superonline projects began.')),
        ('2010', 'Vodafone', T('Vodafone projeleri başladı; Türkiye genelinde ilk geçiş hakkı ve kiralamaları yaptık.', 'Vodafone projects began; we made our first nationwide rights of way and rentals.')),
        ('2023', T('İnternet', 'Internet'), T('İnternet satışına başlayarak kendi servislerimizi başlattık.', 'We launched our own services by starting internet sales.')),
    ]


def regions():
    # harita üzerinde yüzde konumları (yaklaşık coğrafi konum)
    return [
        ('40', T('Güney Marmara Bölgesi', 'South Marmara Region'), 18, 42, 'lg', 'below'),
        ('28', T('Batı Karadeniz Bölgesi', 'Western Black Sea Region'), 32, 20, 'md', 'right'),
        ('19', T('Trakya ve Batı Marmara Bölgesi', 'Thrace and West Marmara Region'), 7, 22, 'sm', 'above'),
        ('13', T('Ege Bölgesi', 'Aegean Region'), 8, 60, 'sm', 'below'),
    ]


def gallery():
    K, M, E, B = T('Kazı ve tesis', 'Excavation and plant'), T('Menhol ve saha', 'Manholes and site'), T('Ek ve test', 'Splicing and testing'), T('Bina içi tesis', 'In-building plant')
    return [
        ('hero.jpg', 'kazi', K, T('Cadde üzerinde altyapı kazı çalışması', 'Infrastructure excavation on a main street')),
        ('saha-kazi-makine.jpg', 'kazi', K, T('Makineli kanal açma çalışması', 'Machine trenching')),
        ('kanal-kablo.jpg', 'kazi', K, T('Kanal içine fiber kablo serimi', 'Laying fiber cable in a trench')),
        ('kanal-ekskavator.jpg', 'kazi', K, T('Ekskavatör ile kanal kazısı', 'Trench excavation with an excavator')),
        ('saha-cadde.jpg', 'kazi', K, T('Cadde boyunca altyapı çalışması', 'Infrastructure work along a street')),
        ('saha-sokak.jpg', 'kazi', K, T('Sokak içi kazı çalışması', 'Excavation on a side street')),
        ('saha-kazi-2.jpg', 'kazi', K, T('Kanal açma makinesi ve menhol', 'Trencher and manhole')),
        ('saha-menhol.jpg', 'menhol', M, T('Yeni menhol montajı', 'Installing a new manhole')),
        ('saha-ekskavator.jpg', 'menhol', M, T('Menhol çevresinde kazı', 'Excavation around a manhole')),
        ('kablo-makara.jpg', 'menhol', M, T('Menhol başında kablo makarası', 'Cable reel at a manhole')),
        ('saha-guvenlik.jpg', 'menhol', M, T('Güvenlik önlemli saha çalışması', 'Site work with safety barriers')),
        ('saha-kavsak.jpg', 'menhol', M, T('Kavşakta altyapı çalışması', 'Infrastructure work at a junction')),
        ('saha-bariyer.jpg', 'menhol', M, T('Saha güvenlik bariyerleri', 'Site safety barriers')),
        ('ek-test.jpg', 'ek', E, T('Fiber ek ve ölçüm çalışması', 'Fiber splicing and measurement')),
        ('sonlandirma.jpg', 'ek', E, T('Fiber kablo sonlandırma', 'Fiber cable termination')),
        ('bina-ici-1.jpg', 'bina', B, T('Bina içi kablo tesisi', 'In-building cable installation')),
    ]


# ---------------------------------------------------------------- iskelet
def head(title, desc, page):
    alts = ''.join(f'<link rel="alternate" hreflang="{lg}" href="{P(page, lg)}">\n' for lg in LANGS)
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="/assets/img/banner-2.jpg">
<meta name="theme-color" content="#07233A">
{alts}<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
<a class="skip" href="#icerik">{T('İçeriğe geç', 'Skip to content')}</a>
'''


def nav_items():
    return [
        ('index', T('Anasayfa', 'Home'), 'index.html', None),
        ('kurumsal', T('Kurumsal', 'Corporate'), 'kurumsal.html', [
            (T('Hakkımızda', 'About Us'), 'kurumsal.html#hakkimizda'),
            (T('Tarihçemiz', 'Our History'), 'kurumsal.html#tarihce'),
            (T('Misyon ve Vizyon', 'Mission and Vision'), 'kurumsal.html#misyon'),
            (T('Değerlerimiz', 'Our Values'), 'kurumsal.html#degerler'),
            (T('Hedeflerimiz', 'Our Goals'), 'kurumsal.html#hedefler'),
            (T('Sertifikalarımız', 'Certificates'), 'sertifikalar.html'),
        ]),
        ('hizmetler', T('Hizmetlerimiz', 'Services'), 'hizmetler.html', None),
        ('medya', T('Medya', 'Media'), 'galeri.html', [
            (T('Foto Galeri', 'Photo Gallery'), 'galeri.html'),
            ('Blog', 'blog.html'),
        ]),
        ('iletisim', T('İletişim', 'Contact'), 'iletisim.html', None),
    ]


CURT = ' aria-current="true"'
SECTION_OF = {'sertifikalar': 'kurumsal', 'galeri': 'medya', 'blog': 'medya', 'blog-yazi': 'medya'}


def header(active, page):
    act = SECTION_OF.get(active, active)
    items = ''
    for key, label, href, sub in nav_items():
        cur = ' aria-current="page"' if key == act else ''
        if sub:
            subs = ''.join(f'<li><a href="{P(h)}">{l}</a></li>' for l, h in sub)
            items += (f'<li class="has-sub"><a href="{P(href)}"{cur}>{label}<span class="caret">{svg(I["down"], 16, 2)}</span></a>'
                      f'<ul class="submenu">{subs}</ul></li>')
        else:
            items += f'<li><a href="{P(href)}"{cur}>{label}</a></li>'
    langs = ''.join(f'<a href="{P(page, lg)}" lang="{lg}" hreflang="{lg}"{CURT if lg == L else ""}><img src="/assets/img/flag-{lg}.svg" alt="" width="21" height="14">{lg.upper()}</a>' for lg in LANGS)
    return f'''<div class="topbar"><div class="container">
<div class="topbar__contact"><a href="{PHONE_HREF}">{svg(I["phone"], 15, 2)}{PHONE}</a><a href="mailto:{MAIL}">{svg(I["mail"], 15, 2)}{MAIL}</a></div>
<div class="topbar__right">
<div class="social"><a href="{FB}" aria-label="Facebook" rel="noopener">{FB_ICON}</a><a href="{IG}" aria-label="Instagram" rel="noopener">{IG_ICON}</a></div>
<div class="lang" aria-label="{T('Dil seçimi', 'Language')}">{langs}</div>
</div>
</div></div>
<header class="site-header">
<div class="container">
<a class="logo" href="{P('index.html')}" aria-label="{T('Yıltem Telekom anasayfa', 'Yıltem Telekom home')}"><img src="/assets/img/logo.svg" alt="Yıltem Telekom" width="200" height="66"></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{T('Menüyü aç', 'Open menu')}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="site-nav" class="nav" aria-label="{T('Ana menü', 'Main menu')}"><ul class="menu">{items}</ul><a class="btn btn--navy nav-cta" href="{P('e-katalog.html')}"{' aria-current="page"' if active == 'e-katalog' else ''}>{svg(I["book"], 18, 2)}E-{T('Katalog', 'Catalogue')}</a></nav>
</div>
</header>
<main id="icerik">
'''


def footer():
    return f'''</main>
<footer class="site-footer">
<div class="container">
<div class="footer-grid">
<div><img class="footer-logo" src="/assets/img/logo.svg" alt="Yıltem Telekom" width="188" height="62"><p>{T("1985'ten bu güne telekomünikasyon sektörünün öncü şirketleri arasındayız.", 'Among the pioneering companies of the telecommunications sector since 1985.')}</p>
<div class="social social--footer"><a href="{FB}" aria-label="Facebook" rel="noopener">{FB_ICON}</a><a href="{IG}" aria-label="Instagram" rel="noopener">{IG_ICON}</a></div></div>
<div><h3>{T('Kurumsal', 'Corporate')}</h3><a href="{P('kurumsal.html#hakkimizda')}">{T('Hakkımızda', 'About Us')}</a><a href="{P('kurumsal.html#tarihce')}">{T('Tarihçemiz', 'Our History')}</a><a href="{P('kurumsal.html#misyon')}">{T('Misyon ve Vizyon', 'Mission and Vision')}</a><a href="{P('sertifikalar.html')}">{T('Sertifikalarımız', 'Certificates')}</a></div>
<div><h3>{T('Keşfedin', 'Explore')}</h3><a href="{P('hizmetler.html')}">{T('Hizmetlerimiz', 'Services')}</a><a href="{P('galeri.html')}">{T('Foto Galeri', 'Photo Gallery')}</a><a href="{P('blog.html')}">Blog</a><a href="{P('e-katalog.html')}">E-{T('Katalog', 'Catalogue')}</a></div>
<div class="footer-contact"><h3>{T('İletişim', 'Contact')}</h3><p>{svg(I["pin"], 16, 2)}<span>{ADDRESS}</span></p><a href="{PHONE_HREF}">{svg(I["phone"], 16, 2)}{PHONE}</a><a href="mailto:{MAIL}">{svg(I["mail"], 16, 2)}{MAIL}</a></div>
</div>
<div class="footer-bottom"><span>© 2026 Yıltem Telekom. {T('Tüm hakları saklıdır.', 'All rights reserved.')}</span><span><a href="/" lang="tr">Türkçe</a> · <a href="/en/" lang="en">English</a> · <a href="/de/" lang="de">Deutsch</a></span></div>
</div>
</footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


def page_hero(title, crumb, text, img, extra=''):
    return f'''<section class="page-hero" style="--bg:url(/assets/img/{img})">
<div class="container">
<nav class="crumbs" aria-label="{T('Konum', 'Breadcrumb')}"><a href="{P('index.html')}">{T('Anasayfa', 'Home')}</a> / {crumb}</nav>
<h1>{title}</h1>
<p>{text}</p>{extra}
</div>
</section>
'''


def cta(title, text, top=True):
    pad = '' if top else ' style="padding-top:0"'
    return f'''<section class="section"{pad}><div class="container">
<div class="band band--img"><div><h2 class="h2">{title}</h2><p>{text}</p></div>
<div class="btn-row"><a class="btn btn--primary" href="{P('iletisim.html')}">{T('Teklif İsteyin', 'Request a Quote')}</a><a class="btn btn--ghost" href="{PHONE_HREF}">{PHONE}</a></div></div>
</div></section>
'''


def criteria_cards():
    return ''.join(f'''<article class="crit"><img src="/assets/img/ikon/{k}.svg" alt="" width="64" height="64"><h3>{t}</h3><p>{d}</p></article>''' for k, t, d in criteria())


def values_block():
    vals = ''.join(f'<li><span class="v-no">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(values()))
    return f'''<section class="trust" id="degerler">
<div class="trust__years"><span class="trust__num">40+</span><span class="trust__word">{T('Yıllık', 'Years of')}</span><span class="trust__sub">{T('Güvenin Eseri', 'Trust at Work')}</span></div>
<div class="trust__values"><div class="trust__head"><span class="eyebrow">{T('Değerlerimiz', 'Our Values')}</span><h2 class="h2">{T('Ekibiz, güveniliriz, çözüm odaklıyız ve disiplinliyiz.', 'Team, reliability, solutions and discipline.')}</h2></div><ol class="values">{vals}</ol></div>
</section>
'''


def map_block():
    fmt = {'tr': '%{}', 'en': '{}%', 'de': '{} %'}[L]
    bubbles = ''.join(f'<li class="bubble bubble--{s} bubble--{pos}" style="left:{x}%;top:{y}%"><span class="bubble__dot" aria-hidden="true"></span><span class="bubble__label"><strong>{fmt.format(p)}</strong>{n}</span></li>'
                      for p, n, x, y, s, pos in regions())
    return f'''<section class="section map-section"><div class="container">
<div class="map-head"><h2 class="h2 h-wide">{T('Güncel devam eden projeler', 'Current ongoing projects', 'Aktuell laufende Projekte')}</h2></div>
<div class="map"><img src="/assets/img/harita.png" alt="{T('Türkiye haritası üzerinde proje bölgeleri', 'Map of Turkey showing project regions')}" width="1600" height="689" loading="lazy"><ul class="bubbles">{bubbles}</ul></div>
</div></section>
'''


def haberdar():
    return f'''<section class="news"><div class="news__img" aria-hidden="true"><img src="/assets/img/haberdar.jpg" alt="" width="992" height="631"></div>
<div class="news__text"><h2 class="h2 h-wide">{T('Haberdar olun', 'Stay informed')}</h2><span class="news__brand">YILTEM TELEKOM</span><p>{T('Topluluğumuza ilişkin güncel haberler için bizi sosyal medya hesaplarımızdan takip edin.', 'Follow us on social media for the latest news from our community.')}</p>
<div class="news__social"><a class="btn btn--navy" href="{FB}" rel="noopener">{FB_ICON}Facebook</a><a class="btn btn--navy" href="{IG}" rel="noopener">{IG_ICON}Instagram</a></div></div>
</section>
'''


def write(name, html):
    path = os.path.join(ROOT, name) if L == 'tr' else os.path.join(ROOT, L, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)


ABOUT_P1 = lambda: T('İlk etapta bakır ve koaksiyel kablolarla şehir içi santral sahaları ve şehirlerarası santral irtibatları olmak üzere Türk Telekom için yüzlerce proje başarıyla teslim edildi. Başarılı çalışmalarımız ve sürekli yenilikleri takip misyonumuzla 2000 yılından sonra fiber optik kablolama çalışmalarına başladık.',
                     'Starting with copper and coaxial cables, we successfully delivered hundreds of projects for Türk Telekom, covering urban exchange areas and intercity exchange links. Driven by our track record and our mission to follow innovation, we moved into fiber optic cabling after 2000.')
ABOUT_P2 = lambda: T("2009'dan bu yana Türk Telekom, Superonline ve Vodafone gibi lider operatörlerin şehir içi ve şehirlerarası fiber optik kablo şebekelerinin altyapı, kablo çekimi, ek, OTDR test, sonlandırma ve bakım-onarım işlerinde hizmet veriyoruz.",
                     'Since 2009 we have provided infrastructure, cable pulling, splicing, OTDR testing, termination and maintenance services for the urban and intercity fiber networks of leading operators such as Türk Telekom, Superonline and Vodafone.')
ABOUT_P3 = lambda: T('Yüzlerce projeyle tescillenen deneyimimizle faaliyet alanımızı ve uzmanlığımızı genişlettik, teknolojiler arası geçişlere ayak uydurduk. Ana hedefimiz, geleceğin bireylerine kaliteli iletişim sahaları oluşturmak.',
                     'Proven by hundreds of projects, we have broadened our field and expertise and kept pace with every technology shift. Our main goal is to create quality communication infrastructure for the people of the future.')


def build():
    svc = services()

    # ============================ ANASAYFA
    svc_tiles = ''.join(f'<a class="svc-tile" href="{P("hizmetler.html")}#{sid}"><span class="svc-tile__icon">{svg(I[ic], 28)}</span><span>{t}</span></a>' for sid, ic, t, d in svc)
    slides = f'''<section class="slider" aria-roledescription="carousel" aria-label="{T('Öne çıkanlar', 'Highlights')}">
<div class="slide is-active" style="--bg:url(/assets/img/banner-2.jpg)" role="group" aria-roledescription="slide" aria-label="1 / 2">
<div class="container slide__inner"><div class="slide__text"><span class="badge">{T("1985'ten bu yana", 'Since 1985')}</span><h1 class="slide__title">{T('Fiber altyapıda kırk yılı aşkın tecrübe', 'Over forty years of fiber infrastructure experience')}</h1><p class="slide__lead">{T('Planlamadan bakıma, telekomünikasyon altyapınızı uçtan uca kuruyoruz.', 'From planning to maintenance, we build your telecom infrastructure end to end.')}</p>
<div class="btn-row"><a class="btn btn--primary" href="{P('hizmetler.html')}">{T('Hizmetlerimiz', 'Our Services')}</a><a class="btn btn--ghost" href="{P('iletisim.html')}">{T('Teklif İsteyin', 'Request a Quote')}</a></div></div></div>
</div>
<div class="slide" style="--bg:url(/assets/img/banner-3.jpg)" role="group" aria-roledescription="slide" aria-label="2 / 2">
<div class="container slide__inner"><div class="slide__text"><span class="badge">{T('Güçlü ve güvenilir iş ortağınız', 'Your strong and reliable partner')}</span><p class="slide__title">{T("Türkiye'nin her yerindeyiz", 'We are everywhere in Turkey')}</p><p class="slide__lead">{T('Marmara, Karadeniz ve Ege bölgelerinde devam eden proje sahalarımızla yanınızdayız.', 'With ongoing project sites across the Marmara, Black Sea and Aegean regions.')}</p>
<div class="btn-row"><a class="btn btn--primary" href="{P('e-katalog.html')}">E-{T('Kataloğu İnceleyin', 'Catalogue')}</a><a class="btn btn--ghost" href="{P('kurumsal.html')}">{T('Kurumsal', 'Corporate')}</a></div></div></div>
</div>
<div class="slider__nav container"><button class="slider__arrow" type="button" data-dir="-1" aria-label="{T('Önceki', 'Previous')}">{svg(I["left"], 22, 2)}</button><div class="slider__dots"><button type="button" aria-label="1" aria-current="true"></button><button type="button" aria-label="2"></button></div><button class="slider__arrow" type="button" data-dir="1" aria-label="{T('Sonraki', 'Next')}">{svg(I["right"], 22, 2)}</button></div>
</section>
'''
    write('index.html', head(T('Yıltem Telekom – Hayatınıza Hız Katar', 'Yıltem Telekom – Speeding Up Your Life'),
                             T("1985'ten beri fiber optik altyapı, kablo tesisi, ek, OTDR test, yatay sondaj ve bakım hizmetleri.", 'Fiber optic infrastructure, cable plant, splicing, OTDR testing, horizontal drilling and maintenance since 1985.'), 'index.html')
          + header('index', 'index.html') + slides + f'''
<section class="criteria"><div class="container criteria__grid">
<div class="criteria__box"><h2>{T('3 Önemli Başarı Kriterimiz', 'Our 3 Key Success Criteria')}</h2><p>{T('Müşteri memnuniyetimizi bu üç kriterle garanti ediyoruz.', 'We guarantee customer satisfaction with these three criteria.')}</p></div>
{criteria_cards()}
</div></section>

<section class="section about"><div class="container about__grid">
<img class="about__img" src="/assets/img/hakkimizda.jpg" alt="{T('Geceleri ışıklarla bezeli dünya', 'Earth at night with city lights')}" width="1400" height="1026" loading="lazy">
<div class="about__text">
<span class="eyebrow">{T('Hakkımızda', 'About Us')}</span>
<h2 class="h2">{T("1985'ten bu güne telekomünikasyon sektörünün öncü şirketleri arasındayız.", 'Among the pioneers of the telecommunications sector since 1985.')}</h2>
<p>{ABOUT_P1()}</p><p>{ABOUT_P2()}</p>
<a class="link-arrow" href="{P('kurumsal.html')}">{T('Daha fazlası', 'Read more')} →</a>
</div></div></section>

{values_block()}

<section class="section section--soft"><div class="container stack" style="gap:40px">
<div class="row-between"><div><span class="eyebrow">{T('Uzmanlık alanlarımız', 'Our areas of expertise')}</span><h2 class="h2">{T('Fiber optik ve altyapıda hizmet kalitesini ve hızını garanti ediyoruz.', 'We guarantee quality and speed in fiber optics and infrastructure.')}</h2></div><a class="link-arrow" href="{P('hizmetler.html')}">{T('Tüm hizmetler', 'All services')} →</a></div>
<div class="svc-tiles">{svc_tiles}</div>
</div></section>

{map_block()}

<section class="section" style="padding-top:0"><div class="container">
<div class="band band--img"><div><span class="eyebrow">{T('Kalite ve sertifikalar', 'Quality and certificates')}</span><h2 class="h2">{T('Belgelenmiş kalite, çevre ve iş güvenliği.', 'Certified quality, environment and safety.')}</h2><p>{T('ISO 9001 Kalite, ISO 14001 Çevre ve ISO 45001 İş Sağlığı ve Güvenliği yönetim sistemleri.', 'ISO 9001 Quality, ISO 14001 Environmental and ISO 45001 Occupational Health and Safety management systems.')}</p></div>
<div class="btn-row"><a class="btn btn--primary" href="{P('sertifikalar.html')}">{T('Sertifikalar', 'Certificates')}</a><a class="btn btn--ghost" href="{P('e-katalog.html')}">E-{T('Katalog', 'Catalogue')}</a></div></div>
</div></section>

{haberdar()}
''' + footer())

    # ============================ KURUMSAL
    hist = ''.join(f'<li><span class="tl-year">{y}</span><h3>{t}</h3><p>{d}</p></li>' for y, t, d in history())
    mission_areas = [(T('Kalite', 'Quality'), T('İşimizin sürekliliğini kalitemiz ve müşteri memnuniyetimizle sağlarız; bu yüzden kalitemize sürekli yatırım yaparız.', 'Quality and customer satisfaction keep our business going, so we invest in quality continuously.')),
                     (T('İş Güvenliği', 'Occupational Safety'), T('İş güvenliği kırmızı çizgimizdir. Hem çalışanlarımızın hem çevremizdeki insanların güvenliğini ön planda tutarız.', 'Safety is our red line. We put the safety of our people and everyone around our sites first.')),
                     (T('Çalışanlarımız', 'Our People'), T('Çalışanlarımızın mesleki gelişimi ve uzmanlığı için sürekli aksiyon alırız.', 'We take continuous action for the professional growth and expertise of our people.')),
                     (T('Süreçlerimiz', 'Our Processes'), T('Operasyonel mükemmelliğe ulaşmak için süreçlerimizi ölçüyor ve sürekli iyileştiriyoruz.', 'We measure and continuously improve our processes to reach operational excellence.'))]
    mis = ''.join(f'<li><span class="v-no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(mission_areas))
    goals = [T('Çevre ve iş sağlığı risklerini analiz ederek kaynağında önlemek', 'Analysing environmental and health risks and preventing them at source'),
             T('Çevrenin korunmasını ve kirliliğin önlenmesini sağlamak', 'Protecting the environment and preventing pollution'),
             T('Kalite, çevre, iş sağlığı ve güvenliği sistemlerini sürekli iyileştirmek', 'Continuously improving our quality, environmental and OHS systems'),
             T('Eğitim ihtiyaçlarını belirleyip çalışanlarımızı eğitmek', 'Identifying training needs and training our people'),
             T('Uygun çalışma ortamı için teknolojik gelişmeleri takip etmek', 'Following technology for a suitable working environment'),
             T('İnsan ve çevre sağlığına uygun malzeme ve ekipman seçmek', 'Choosing materials and equipment that are safe for people and nature'),
             T('Doğal kaynakları verimli kullanmak, geri dönüşümü desteklemek', 'Using natural resources efficiently and supporting recycling'),
             T('Politikalarımızı düzenli olarak gözden geçirmek', 'Reviewing our policies regularly')]
    goal_li = ''.join(f'<li>{svg(I["check"], 22, 2.2)}<span>{g}</span></li>' for g in goals)
    chips = ''.join(f'<a href="#{a}">{l}</a>' for a, l in [('hakkimizda', T('Hakkımızda', 'About Us')), ('tarihce', T('Tarihçemiz', 'History')), ('misyon', T('Misyon ve Vizyon', 'Mission and Vision')), ('degerler', T('Değerlerimiz', 'Values')), ('hedefler', T('Hedeflerimiz', 'Goals'))])
    write('kurumsal.html', head(T('Kurumsal – Yıltem Telekom', 'Corporate – Yıltem Telekom'), T("Yıltem Telekom'un hikâyesi, tarihçesi, misyonu, vizyonu, değerleri ve hedefleri.", "Yıltem Telekom's story, history, mission, vision, values and goals."), 'kurumsal.html')
          + header('kurumsal', 'kurumsal.html')
          + page_hero(T('Kurumsal', 'Corporate'), T('Kurumsal', 'Corporate'), T("1985'ten bu güne telekomünikasyon sektörünün öncü şirketleri arasındayız.", 'Among the pioneers of the telecommunications sector since 1985.'), 'hakkimizda.jpg', f'\n<div class="chips">{chips}</div>') + f'''
<section id="hakkimizda" class="section"><div class="container split" style="align-items:flex-start">
<div class="stack">
<div><span class="eyebrow">{T('Hakkımızda', 'About Us')}</span><h2 class="h2">{T('Türkiye’nin ilk kablolarını döşeyen şirketler arasındayız.', 'We were among the companies that laid Turkey’s first cables.')}</h2></div>
<p class="lead">{ABOUT_P1()}</p><p class="lead">{ABOUT_P2()}</p><p class="lead">{ABOUT_P3()}</p>
</div>
<div class="fact-panel">
<span class="fact-panel__label">{T('Güçlü ve güvenilir iş ortağınız', 'Your strong and reliable partner')}</span>
<p class="fact-panel__p">{T("Telekom sektöründe uzun yıllara dayanan tecrübesiyle YILTEM, Türkiye'de ve dünyada birinci sınıf operatör ve servis sağlayıcılarla kritik ağ altyapısı ve telekomünikasyon sistemlerinin tasarımı, kurulumu, bakımı ve onarımında güçlü ve güvenilir bir ortaktır.", 'With many years in the telecom sector, YILTEM is a strong and reliable partner to first-class operators and service providers in Turkey and abroad for the design, installation, maintenance and repair of mission-critical network infrastructure and telecom systems.')}</p>
<p class="fact-panel__p">{T('Teknik bilgi birikimimiz ve deneyimli ekiplerimizle, şartnamelere uygun ve etik ilkelerden taviz vermeden anahtar teslim fiber optik altyapı tesisleri kuruyoruz.', 'With our technical know-how and experienced teams, we build turnkey fiber optic infrastructure to specification, without compromising on ethics.')}</p>
<dl><div><dt>1985</dt><dd>{T('Kuruluş', 'Founded')}</dd></div><div><dt>10</dt><dd>{T('Uzmanlık alanı', 'Areas of expertise')}</dd></div><div><dt>3 ISO</dt><dd>{T('Belge', 'Certificates')}</dd></div></dl>
</div>
</div></section>

<section id="tarihce" class="section section--soft"><div class="container stack" style="gap:40px">
<div><span class="eyebrow">{T('Tarihçemiz', 'Our History')}</span><h2 class="h2">{T("Türkiye'nin ilk altyapısını oluşturan şirketler arasındayız.", "We helped build Turkey's first infrastructure.")}</h2></div>
<ol class="history">{hist}</ol>
</div></section>

<section id="misyon" class="section"><div class="container stack" style="gap:36px">
<div class="split" style="align-items:flex-start;gap:48px">
<div class="stack"><span class="eyebrow">{T('Misyonumuz', 'Our Mission')}</span><h2 class="h2">{T('Kusursuz, kaliteli ve zamanında.', 'Flawless, high-quality and on time.')}</h2><p class="lead">{T('Telekomünikasyon alanında üstlendiğimiz tüm işleri uluslararası standartlar çerçevesinde kusursuz, kaliteli ve zamanında tamamlayarak müşterilerimizin ihtiyaç ve beklentilerini tam olarak karşılamak. Bu amaçla dört alana sürekli yatırım yapıyoruz:', 'To fully meet our clients’ needs by completing every telecom project flawlessly, to international standards and on time. To that end we invest continuously in four areas:')}</p></div>
<div class="vm-card"><span class="eyebrow">{T('Vizyonumuz', 'Our Vision')}</span><p>{T('Hızlı ve güncel çözümler sunarak Türkiye ve dünya pazarındaki payımızı artırmak ve güçlü, güvenilir bir çözüm ortağı olmak.', 'To grow our share in Turkey and worldwide by offering fast, up-to-date solutions, and to be a strong and reliable solution partner.')}</p><p>{T('Uluslararası platformda kalitesiyle adından söz ettiren telekomünikasyon firmaları arasında yer almak.', 'To be among the telecom companies known internationally for their quality.')}</p></div>
</div>
<ol class="mission">{mis}</ol>
</div></section>

{values_block()}

<section id="hedefler" class="section"><div class="container stack" style="gap:36px">
<div style="max-width:760px"><span class="eyebrow">{T('Hedeflerimiz', 'Our Goals')}</span><h2 class="h2">{T('Kaliteli, çevreye duyarlı ve zamanında.', 'Quality, environmentally aware and on time.')}</h2><p class="lead" style="margin-top:16px">{T('Temel hedefimiz; projeleri uluslararası standartlara ve mevzuata uygun, kaliteli ve çevreye duyarlı biçimde, süresinde tamamlamaktır.', 'Our core goal is to complete projects on schedule, to international standards and regulations, with quality and care for the environment.')}</p></div>
<h3 style="font-size:20px">{T('Yönetim sistemimizin amacı', 'Aims of our management system')}</h3>
<ul class="checks">{goal_li}</ul>
</div></section>
''' + cta(T('Altyapı projeniz için birlikte çalışalım.', "Let's work together on your infrastructure project."), T('Keşiften teslime tek ekip.', 'One team from survey to handover.'), top=False) + footer())

    # ============================ HİZMETLER
    cards = ''.join(f'<article class="svc-card" id="{sid}"><span class="svc-card__icon">{svg(I[ic], 30)}</span><span class="card__no">{i+1:02d}</span><h2>{t}</h2><p>{d}</p></article>' for i, (sid, ic, t, d) in enumerate(svc))
    write('hizmetler.html', head(T('Hizmetlerimiz – Yıltem Telekom', 'Services – Yıltem Telekom'), T('Planlama, fiber optik kablo tesisi, FTTH, ek ve OTDR test, yatay sondaj, bakım ve onarım hizmetleri.', 'Planning, fiber optic cable plant, FTTH, splicing and OTDR testing, horizontal drilling, maintenance and repair.'), 'hizmetler.html')
          + header('hizmetler', 'hizmetler.html')
          + page_hero(T('Hizmetlerimiz', 'Our Services'), T('Hizmetlerimiz', 'Services'), T('Fiber optik ve altyapı konusundaki uzmanlık alanlarımızla hizmet kalitesini ve hızını garanti ediyoruz.', 'With our expertise in fiber optics and infrastructure, we guarantee quality and speed of service.'), 'bg-fiber.jpg') + f'''
<section class="section"><div class="container svc-cards">{cards}</div></section>
<section class="section section--soft"><div class="container stack" style="gap:32px">
<div><span class="eyebrow">{T('Müşteri memnuniyeti', 'Customer satisfaction')}</span><h2 class="h2">{T('3 önemli başarı kriterimiz', 'Our 3 key success criteria')}</h2></div>
<div class="crit-row">{criteria_cards()}</div>
</div></section>
''' + cta(T('Projeniz için keşif planlayalım.', "Let's plan a survey for your project."), T('Bize ulaşın, ihtiyacınıza uygun çözümü birlikte belirleyelim.', 'Get in touch and we will find the right solution together.')) + footer())

    # ============================ SERTİFİKALAR
    certs = [('ISO 9001:2015', 'iso-9001', 'QMS-08982', T('Kalite Yönetim Sistemi', 'Quality Management System'), T('Projelerin standartlara uygun ve tutarlı kalitede yürütülmesi.', 'Delivering projects to standard with consistent quality.')),
             ('ISO 14001:2015', 'iso-14001', 'EMS-08982', T('Çevre Yönetim Sistemi', 'Environmental Management System'), T('Çevrenin korunması ve kirliliğin önlenmesi.', 'Protecting the environment and preventing pollution.')),
             ('ISO 45001:2018', 'iso-45001', 'ISO-03611', T('İş Sağlığı ve Güvenliği Yönetim Sistemi', 'Occupational Health and Safety Management System'), T('Saha risklerinin kaynağında önlenmesi ve güvenli çalışma.', 'Preventing site risks at source and working safely.'))]
    cc = ''.join(f'<article class="card cert"><button class="cert__btn" type="button" data-full="/assets/img/sertifika/{f}.jpg" aria-label="{T("Büyüt", "Enlarge")}: {c}"><img src="/assets/img/sertifika/{f}-k.jpg" alt="{c} {t} {T("sertifikası", "certificate")}" width="640" height="905" loading="lazy"></button><div class="card__body"><span class="cert__code">{c}</span><h2 class="h3">{t}</h2><p>{d}</p><dl class="cert__meta"><div><dt>{T("Belge no", "Certificate no.")}</dt><dd>{no}</dd></div><div><dt>{T("Belgelendiren", "Certified by")}</dt><dd>IQR Certification</dd></div></dl></div></article>' for c, f, no, t, d in certs)
    write('sertifikalar.html', head(T('Sertifikalarımız – Yıltem Telekom', 'Certificates – Yıltem Telekom'), T('ISO 9001, ISO 14001 ve ISO 45001 yönetim sistemi belgelerimiz.', 'Our ISO 9001, ISO 14001 and ISO 45001 management system certificates.'), 'sertifikalar.html')
          + header('sertifikalar', 'sertifikalar.html')
          + page_hero(T('Sertifikalarımız', 'Our Certificates'), T('Sertifikalarımız', 'Certificates'), T('Kalite, çevre ile iş sağlığı ve güvenliği yönetim sistemlerimiz uluslararası standartlarla belgelidir.', 'Our quality, environmental and occupational health and safety systems are certified to international standards.'), 'bg-akis.jpg') + f'''
<section class="section"><div class="container grid">{cc}</div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="{T('Sertifika', 'Certificate')}"><button type="button" aria-label="{T('Kapat', 'Close')}">×</button><img src="" alt=""></div>
<section class="section section--soft"><div class="container split">
<div class="stack"><h2 class="h2">{T('Belgeler sürekli iyileştirmenin parçası.', 'Certification is part of continuous improvement.')}</h2><p class="lead">{T('Eğitim ihtiyaçlarını düzenli olarak belirliyor, iç denetimler yapıyor ve politikalarımızı periyodik olarak gözden geçiriyoruz.', 'We regularly identify training needs, run internal audits and review our policies periodically.')}</p></div>
<div><a class="btn btn--navy" href="{P('kurumsal.html#hedefler')}">{T('Hedeflerimizi İnceleyin', 'See Our Goals')}</a></div>
</div></section>
''' + footer())

    # ============================ GALERİ
    gal = gallery()
    cats = [('tumu', T('Tümü', 'All'))] + list(dict.fromkeys((c, cl) for _, c, cl, _ in gal))
    filters = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "tumu" else "false"}">{l}</button>' for k, l in cats)
    figs = ''.join(f'<figure data-cat="{c}"><button type="button" aria-label="{T("Büyüt", "Enlarge")}: {a}"><img src="/assets/img/{f}" alt="{a}" loading="lazy"></button><figcaption>{cl}</figcaption></figure>' for f, c, cl, a in gal)
    write('galeri.html', head(T('Foto Galeri – Yıltem Telekom', 'Photo Gallery – Yıltem Telekom'), T('Sahadaki ekiplerimizden ve projelerimizden fotoğraflar.', 'Photos from our field teams and projects.'), 'galeri.html')
          + header('galeri', 'galeri.html')
          + page_hero(T('Foto Galeri', 'Photo Gallery'), T('Medya', 'Media') + ' / ' + T('Foto Galeri', 'Photo Gallery'), T('Sahadaki ekiplerimizden ve tamamladığımız projelerden kareler.', 'Moments from our field teams and completed projects.'), 'bg-sehir.jpg') + f'''
<section class="section" style="padding-top:64px"><div class="container stack" style="gap:28px">
<div class="filters" role="group" aria-label="{T('Kategori filtresi', 'Category filter')}">{filters}</div>
<div class="gallery">{figs}</div>
</div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="{T('Fotoğraf', 'Photo')}"><button type="button" aria-label="{T('Kapat', 'Close')}">×</button><img src="" alt=""></div>
''' + footer())

    # ============================ BLOG
    write('blog.html', head('Blog – Yıltem Telekom', T('Fiber optik ve telekomünikasyon altyapısı üzerine yazılar.', 'Articles on fiber optics and telecom infrastructure.'), 'blog.html')
          + header('blog', 'blog.html')
          + page_hero('Blog', T('Medya', 'Media') + ' / Blog', T('Fiber optik ve telekomünikasyon altyapısı üzerine yazılar.', 'Articles on fiber optics and telecom infrastructure.'), 'bg-sehir.jpg') + f'''
<section class="section" style="padding-top:72px"><div class="container">
<a class="post-card" href="{P('blog/fiber-nedir.html')}"><img src="/assets/img/fiber-yakin.jpg" alt="{T('Yakından fiber optik lifler', 'Close-up of fiber optic strands')}" loading="lazy"><div><span class="meta">{T('20 Ağustos 2024', '20 August 2024', '20. August 2024')} · {T('Fiber Optik', 'Fiber Optics')}</span><h2 class="h2" style="font-size:30px">{T('Fiber Nedir? Neden Önemlidir?', 'What Is Fiber and Why Does It Matter?')}</h2><p>{T('Fiber, veriyi optik kablolar üzerinden ışıkla taşıyan yüksek hızlı bir internet teknolojisidir. Bakır kablolara göre neden daha hızlı ve güvenilir olduğunu anlatıyoruz.', 'Fiber is a high-speed technology that carries data as light through optical cables. Here is why it is faster and more reliable than copper.')}</p><span class="link-arrow">{T('Yazıyı okuyun', 'Read the article')} →</span></div></a>
</div></section>
''' + footer())

    li = T(['Yüksek bant genişliği: video, bulut ve akıllı şehir uygulamaları için gereken kapasiteyi sağlar.', 'Uzun mesafe: şehirlerarası ağlarda sinyal kaybı düşüktür.', 'Güvenilirlik: hava koşulları ve elektriksel parazitten daha az etkilenir.', 'Geleceğe hazırlık: aynı altyapı ileride daha yüksek hızlara taşınabilir.'],
           ['High bandwidth: the capacity needed for video, cloud and smart-city services.', 'Long distance: low signal loss across intercity networks.', 'Reliability: less affected by weather and electrical interference.', 'Future-ready: the same plant can be upgraded to higher speeds later.'])
    write('blog/fiber-nedir.html', head(T('Fiber Nedir? Neden Önemlidir? – Yıltem Telekom', 'What Is Fiber and Why Does It Matter? – Yıltem Telekom'), T('Fiber optik internetin ne olduğu, bakırdan farkı ve neden önemli olduğu.', 'What fiber optic internet is, how it differs from copper and why it matters.'), 'blog/fiber-nedir.html')
          + header('blog-yazi', 'blog/fiber-nedir.html') + f'''
<article class="article">
<nav class="crumbs" aria-label="{T('Konum', 'Breadcrumb')}"><a href="{P('index.html')}">{T('Anasayfa', 'Home')}</a> / <a href="{P('blog.html')}">Blog</a></nav>
<span class="meta">{T('20 Ağustos 2024', '20 August 2024', '20. August 2024')} · {T('Fiber Optik', 'Fiber Optics')}</span>
<h1>{T('Fiber Nedir? Neden Önemlidir?', 'What Is Fiber and Why Does It Matter?')}</h1>
<img class="rounded-img" src="/assets/img/fiber-mavi.jpg" alt="{T('Işık taşıyan mavi fiber optik lifler', 'Blue fiber optic strands carrying light')}" style="aspect-ratio:16/9">
<p>{T('Fiber, veriyi optik kablolar içindeki ince cam veya plastik lifler aracılığıyla ışık sinyalleri olarak taşıyan yüksek hızlı bir iletişim teknolojisidir. Veriyi neredeyse ışık hızında ileten fiber, geleneksel bakır kablolara göre çok daha hızlı ve güvenilirdir.', 'Fiber is a high-speed communication technology that carries data as light signals through thin glass or plastic strands inside optical cables. Transmitting data at close to the speed of light, it is far faster and more reliable than traditional copper.')}</p>
<h2>{T('Bakırdan farkı ne?', 'How is it different from copper?')}</h2>
<p>{T('Bakır kablolar veriyi elektrik sinyaliyle taşır; mesafe uzadıkça sinyal zayıflar ve elektromanyetik parazitten etkilenir. Fiber optik kablolarda ise sinyal ışıkla taşındığı için kayıp çok daha düşüktür ve parazitten etkilenmez.', 'Copper carries data as electrical signals, which weaken over distance and suffer from electromagnetic interference. Fiber carries the signal as light, so losses are much lower and interference is not an issue.')}</p>
<h2>{T('Neden önemli?', 'Why does it matter?')}</h2>
<ul>{''.join(f'<li>{x}</li>' for x in li)}</ul>
<h2>{T('Doğru kurulum fark yaratır', 'Proper installation makes the difference')}</h2>
<p>{T('Fiberin performansı, kablonun nasıl serildiğine, eklerin ne kadar özenle yapıldığına ve OTDR testleriyle doğrulanmasına bağlıdır. Yıltem Telekom olarak planlamadan test ve bakıma kadar her aşamayı kendi ekibimizle yürütüyoruz.', 'Fiber performance depends on how the cable is laid, how carefully it is spliced and how it is verified with OTDR tests. At Yıltem Telekom our own teams handle every stage from planning to testing and maintenance.')}</p>
<div class="band" style="padding:32px;margin-top:12px"><div><h2 style="font-size:22px;margin:0">{T('Fiber altyapı projeniz mi var?', 'Planning a fiber project?')}</h2></div><a class="btn btn--primary" href="{P('iletisim.html')}">{T('Bize Ulaşın', 'Contact Us')}</a></div>
<a class="link-arrow" href="{P('blog.html')}">← {T('Tüm yazılar', 'All articles')}</a>
</article>
''' + footer())

    # ============================ E-KATALOG
    lang_dir = L
    pdf = '/assets/katalog/yiltem-katalog-tr.pdf' if L == 'tr' else '/assets/katalog/yiltem-katalog-de-en.pdf'
    thumbs = ''.join(f'<button type="button" data-page="{n}" aria-label="{T("Sayfa", "Page")} {n}"{" aria-current=\"true\"" if n == 1 else ""}><img src="/assets/katalog/{lang_dir}/{n:02d}-k.jpg" alt="" loading="lazy" width="240" height="170"></button>' for n in range(1, 17))
    write('e-katalog.html', head(T('E-Katalog – Yıltem Telekom', 'E-Catalogue – Yıltem Telekom'), T('Yıltem Telekom dijital kataloğunu sayfa sayfa inceleyin veya PDF olarak indirin.', 'Browse the Yıltem Telekom digital catalogue page by page or download the PDF.'), 'e-katalog.html')
          + header('e-katalog', 'e-katalog.html')
          + page_hero('E-' + T('Katalog', 'Catalogue'), 'E-' + T('Katalog', 'Catalogue'), T('Kurumsal kataloğumuzu sayfa sayfa inceleyin ya da PDF olarak indirin.', 'Browse our corporate catalogue page by page or download it as a PDF.'), 'banner-2.jpg') + f'''
<section class="section" style="padding-top:56px"><div class="container">
<div class="flip" data-pages="16" data-base="/assets/katalog/{lang_dir}/" data-label="{T('Sayfa', 'Page')}">
<div class="flip__stage">
<button class="flip__arrow" type="button" data-dir="-1" aria-label="{T('Önceki sayfa', 'Previous page')}">{svg(I["left"], 26, 2)}</button>
<img class="flip__page" src="/assets/katalog/{lang_dir}/01.jpg" alt="{T('Katalog sayfası', 'Catalogue page')} 1" width="1754" height="1241">
<button class="flip__arrow" type="button" data-dir="1" aria-label="{T('Sonraki sayfa', 'Next page')}">{svg(I["right"], 26, 2)}</button>
</div>
<div class="flip__bar"><span class="flip__count" aria-live="polite">1 / 16</span>
<div class="btn-row"><button class="btn btn--outline flip__full" type="button">{svg(I["expand"], 18, 2)}{T('Tam ekran', 'Full screen')}</button><a class="btn btn--navy" href="{pdf}" download>{svg(I["download"], 18, 2)}{T('PDF indir', 'Download PDF')}</a></div></div>
<div class="flip__thumbs">{thumbs}</div>
</div>
</div></section>
''' + footer())

    # ============================ İLETİŞİM
    services_opts = ''.join(f'<option>{t}</option>' for _, _, t, _ in svc) + f'<option>{T("Diğer", "Other")}</option>'
    write('iletisim.html', head(T('İletişim – Yıltem Telekom', 'Contact – Yıltem Telekom'), T('Yıltem Telekom iletişim bilgileri, adres ve teklif formu.', 'Yıltem Telekom contact details, address and quote form.'), 'iletisim.html')
          + header('iletisim', 'iletisim.html')
          + page_hero(T('İletişim', 'Contact'), T('İletişim', 'Contact'), T('Projeniz, teklif talebiniz veya sorularınız için bize ulaşın.', 'Contact us about your project, a quote or any question.'), 'banner-3.jpg') + f'''
<section class="section" style="padding-top:64px;padding-bottom:32px"><div class="container info-cards">
<a class="info-card" href="{PHONE_HREF}">{svg(I["phone"], 26, 2)}<strong>{T('Telefon', 'Phone')}</strong><span>{PHONE}</span></a>
<div class="info-card">{svg(I["fax"], 26, 2)}<strong>{T('Faks', 'Fax')}</strong><span>{FAX}</span></div>
<a class="info-card" href="mailto:{MAIL}">{svg(I["mail"], 26, 2)}<strong>{T('E-posta', 'Email')}</strong><span>{MAIL}</span></a>
<div class="info-card">{svg(I["pin"], 26, 2)}<strong>{T('Adres', 'Address')}</strong><span>{ADDRESS}</span></div>
</div></section>
<section class="section" style="padding-top:0"><div class="container split" style="align-items:stretch">
<form class="form" data-mailto="{MAIL}" data-subject="{T('Web sitesi teklif talebi', 'Website quote request')}">
<h2 style="font-size:24px">{T('Teklif ve bilgi formu', 'Quote and information form')}</h2>
<div class="row"><label>{T('Ad Soyad', 'Full name')}<input name="{T('Ad Soyad', 'Name')}" type="text" autocomplete="name" required></label><label>{T('Firma', 'Company')}<input name="{T('Firma', 'Company')}" type="text" autocomplete="organization"></label></div>
<div class="row"><label>{T('Telefon', 'Phone')}<input name="{T('Telefon', 'Phone')}" type="tel" autocomplete="tel" required></label><label>{T('E-posta', 'Email')}<input name="{T('E-posta', 'Email')}" type="email" autocomplete="email"></label></div>
<label>{T('İlgilendiğiniz hizmet', 'Service of interest')}<select name="{T('Hizmet', 'Service')}">{services_opts}</select></label>
<label>{T('Mesajınız', 'Message')}<textarea name="{T('Mesaj', 'Message')}" rows="5" required></textarea></label>
<button class="btn btn--navy" type="submit">{T('Gönder', 'Send')}</button>
<p class="form-note">{T("Gönder'e bastığınızda bilgileriniz e-posta uygulamanızda hazır bir mesaj olarak açılır.", 'When you press Send, your details open as a ready-made message in your email app.')}</p>
</form>
<iframe class="map-embed" title="{T('Yıltem Telekom konumu', 'Yıltem Telekom location')}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=40.7755,29.9760&z=16&output=embed"></iframe>
</div></section>
''' + footer())

    # ============================ 404
    write('404.html', head(T('Sayfa bulunamadı – Yıltem Telekom', 'Page not found – Yıltem Telekom'), T('Aradığınız sayfa bulunamadı.', 'The page you are looking for was not found.'), 'index.html')
          + header('', 'index.html') + f'''
<section class="section"><div class="container stack" style="align-items:flex-start;min-height:40vh;justify-content:center">
<span class="eyebrow">404</span><h1 class="h2">{T('Aradığınız sayfa bulunamadı.', 'Page not found.')}</h1><p class="lead">{T('Sayfa taşınmış ya da kaldırılmış olabilir.', 'It may have been moved or removed.')}</p>
<a class="btn btn--navy" href="{P('index.html')}">{T('Anasayfaya dön', 'Back to home')}</a>
</div></section>
''' + footer())


if __name__ == '__main__':
    for L in LANGS:
        build()
    if MISSING:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'de-missing.json'), 'w', encoding='utf-8') as f:
            json.dump(sorted(MISSING), f, ensure_ascii=False, indent=1)
        print('Almanca çevirisi eksik:', len(MISSING))
    print('ok')
