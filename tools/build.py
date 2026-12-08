import os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CUR = ' aria-current="page"'
NAV = [('index', 'Anasayfa', 'index.html'), ('kurumsal', 'Kurumsal', 'kurumsal.html'),
       ('hizmetler', 'Hizmetlerimiz', 'hizmetler.html'), ('sertifikalar', 'Sertifikalar', 'sertifikalar.html'),
       ('galeri', 'Foto Galeri', 'galeri.html'), ('blog', 'Blog', 'blog.html'), ('iletisim', 'İletişim', 'iletisim.html')]

CHECK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'

ICONS = [
    '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>',
    '<path d="M12 3v18M7 6h10M8 10h8"/><path d="M3 21h18"/><path d="M7 6c-2 3-2 6 0 9M17 6c2 3 2 6 0 9"/>',
    '<path d="M4 7h13l-3-3M20 17H7l3 3"/>',
    '<path d="M3 12h4l2-6 4 12 2-6h6"/>',
    '<path d="M3 11 12 4l9 7v9H3z"/><path d="M9 20v-5h6v5"/>',
    '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    '<path d="M3 7h18"/><path d="M4 15h11l3-2-3-2H4z"/>',
    '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.8-.6-.6-2.8z"/>',
    '<circle cx="12" cy="12" r="2"/><path d="M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.6 5.6a9 9 0 0 0 0 12.8M18.4 5.6a9 9 0 0 1 0 12.8"/>',
]


def icon(i, size=40):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[i]}</svg>'


SERVICES = [
    ('Planlama, Projelendirme ve Geçiş Hakları', 'Şebeke altyapısını ihtiyaca göre planlıyor ve projelendiriyor; geçiş hakkı izinlerini ilgili kurumlarla yönetiyoruz.', 'saha-cadde.jpg'),
    ('Yeraltı ve Havai Fiber Optik Kablo Tesisi', 'Yeraltı ve havai güzergâhlarda fiber optik kabloyu seriyor, tesis ediyor ve mevcut ağa entegre ediyoruz.', 'kanal-kablo.jpg'),
    ('Altyapı Revizyon ve Deplase Hizmetleri', 'Mevcut altyapıyı revize ediyor, yeniliyor ve yol, inşaat gibi çalışmalarda güvenle deplase ediyoruz.', 'kanal-ekskavator.jpg'),
    ('Fiber Optik Kablo Ek, Sonlandırma ve OTDR Test', 'Ek ve sonlandırma işlemlerini yapıyor, OTDR testleriyle hattın performansını ölçüp raporluyoruz.', 'ek-test.jpg'),
    ('Son Kullanıcıya Fiber Optik Kablo Tesisi', 'Fiber kabloyu son kullanıcıya kadar ulaştırıyor, bağlantıyı kurup devreye alıyoruz.', 'bina-ici-1.jpg'),
    ('Saha Kiralama, Survey ve Keşif', 'Altyapı projeleri için saha kiralama, keşif ve survey çalışmalarını yürütüyoruz.', 'saha-guvenlik.jpg'),
    ('Yatay Sondaj Geçişi', 'Yatay sondaj yöntemiyle yol ve engellerin altından kazısız geçişler oluşturuyoruz.', 'kablo-makara.jpg'),
    ('Bakım ve Onarım', 'Telekom sistemleri ve fiber altyapının düzenli bakımını ve arıza onarımlarını yapıyoruz.', 'sonlandirma.jpg'),
    ('Fiber Optik, Sinyalizasyon ve Transmisyon', 'Fiber optik, sinyalizasyon ve transmisyon altyapılarında uzman çözümler sunuyoruz.', 'fiber-mavi.jpg'),
]

GALLERY = [
    ('hero.jpg', 'kazi', 'Kazı ve tesis', 'Cadde üzerinde altyapı kazı çalışması'),
    ('saha-kazi-makine.jpg', 'kazi', 'Kazı ve tesis', 'Makineli kanal açma çalışması'),
    ('kanal-kablo.jpg', 'kazi', 'Kazı ve tesis', 'Kanal içine fiber kablo serimi'),
    ('kanal-ekskavator.jpg', 'kazi', 'Kazı ve tesis', 'Ekskavatör ile kanal kazısı'),
    ('saha-cadde.jpg', 'kazi', 'Kazı ve tesis', 'Cadde boyunca altyapı çalışması'),
    ('saha-sokak.jpg', 'kazi', 'Kazı ve tesis', 'Sokak içi kazı çalışması'),
    ('saha-kazi-2.jpg', 'kazi', 'Kazı ve tesis', 'Kanal açma makinesi ve menhol'),
    ('saha-menhol.jpg', 'menhol', 'Menhol ve saha', 'Yeni menhol montajı'),
    ('saha-ekskavator.jpg', 'menhol', 'Menhol ve saha', 'Menhol çevresinde kazı'),
    ('kablo-makara.jpg', 'menhol', 'Menhol ve saha', 'Menhol başında kablo makarası'),
    ('saha-guvenlik.jpg', 'menhol', 'Menhol ve saha', 'Güvenlik önlemli saha çalışması'),
    ('saha-kavsak.jpg', 'menhol', 'Menhol ve saha', 'Kavşakta altyapı çalışması'),
    ('saha-bariyer.jpg', 'menhol', 'Menhol ve saha', 'Saha güvenlik bariyerleri'),
    ('ek-test.jpg', 'ek', 'Ek ve test', 'Fiber ek ve ölçüm çalışması'),
    ('sonlandirma.jpg', 'ek', 'Ek ve test', 'Fiber kablo sonlandırma'),
    ('bina-ici-1.jpg', 'bina', 'Bina içi tesis', 'Bina içi kablo tesisi'),
]


def head(title, desc, depth=''):
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="/assets/img/fiber-mavi.jpg">
<meta name="theme-color" content="#1A385A">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
'''


def header(active):
    links = ''.join(
        f'<a href="/{href}"{CUR if key == active else ""}>{label}</a>'
        for key, label, href in NAV)
    return f'''<header class="site-header">
<div class="container">
<a class="logo" href="/" aria-label="Yıltem Telekom anasayfa"><img src="/assets/img/logo.svg" alt="Yıltem Telekom" width="146" height="48"></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menüyü aç"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="site-nav" class="nav" aria-label="Ana menü">{links}<a class="btn btn--primary" href="/iletisim.html">Teklif Al</a></nav>
</div>
</header>
<main>
'''


FOOTER = '''</main>
<footer class="site-footer">
<div class="container">
<div class="footer-grid">
<div><img class="footer-logo" src="/assets/img/logo-beyaz.svg" alt="Yıltem Telekom" width="158" height="52"><p>1985'ten beri telekomünikasyon altyapısında planlama, fiber optik kablo tesisi ve bakım hizmetleri.</p></div>
<div><h3>Kurumsal</h3><a href="/kurumsal.html">Hakkımızda</a><a href="/kurumsal.html#hedefler">Hedeflerimiz</a><a href="/kurumsal.html#vizyon">Vizyon ve Misyon</a><a href="/sertifikalar.html">Sertifikalarımız</a></div>
<div><h3>Keşfedin</h3><a href="/hizmetler.html">Hizmetlerimiz</a><a href="/galeri.html">Foto Galeri</a><a href="/blog.html">Blog</a><a href="/iletisim.html">İletişim</a></div>
<div><h3>İletişim</h3><p>Birlik İş Merkezi Kat:2, İzmit / Kocaeli</p><a href="tel:+902623251550">+90 262 325 15 50</a><a href="mailto:info@yiltemtelekom.com">info@yiltemtelekom.com</a></div>
</div>
<div class="footer-bottom"><span>© 2026 Yıltem Telekom. Tüm hakları saklıdır.</span><div><a href="https://www.instagram.com/yiltemtelekom/" rel="noopener">Instagram</a><a href="https://www.facebook.com/yiltemtelekom/" rel="noopener">Facebook</a></div></div>
</div>
</footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''


def page_hero(title, crumb, text, img=None, extra=''):
    style = f' style="background-image:url(/assets/img/{img})"' if img else ''
    cls = 'page-hero has-img' if img else 'page-hero'
    return f'''<section class="{cls}"{style}>
<div class="container">
<nav class="crumbs" aria-label="Konum"><a href="/">Anasayfa</a> / {crumb}</nav>
<h1>{title}</h1>
<p>{text}</p>{extra}
</div>
</section>
'''


def cta(title, text, top=False):
    pad = '' if top else ' style="padding-top:0"'
    return f'''<section class="section"{pad}><div class="container">
<div class="band band--img"><div><h2 class="h2">{title}</h2><p>{text}</p></div>
<div class="btn-row"><a class="btn btn--primary" href="/iletisim.html">Teklif İsteyin</a><a class="btn btn--ghost" href="tel:+902623251550">0262 325 15 50</a></div></div>
</div></section>
'''


def write(name, html):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)


# ---------- Anasayfa ----------
svc_cards = ''.join(f'''<article class="card"><div class="card__body"><div class="row-icon"><div class="num-badge">{icon(i, 26)}</div><span class="card__no">{i+1:02d}</span></div><h3>{t}</h3><p>{d}</p></div></article>''' for i, (t, d, _) in enumerate(SERVICES))
home_gal = ''.join(f'<img class="rounded-img" src="/assets/img/{f}" alt="{a}" loading="lazy" style="aspect-ratio:4/3">' for f, _, _, a in [GALLERY[1], GALLERY[13], GALLERY[2], GALLERY[15]])
write('index.html', head('Yıltem Telekom – Hayatınıza Hız Katar', "1985'ten beri Kocaeli merkezli fiber optik altyapı, kablo tesisi, ek, OTDR test ve bakım hizmetleri.") + header('index') + f'''
<section class="hero">
<div class="container">
<span class="badge">1985'ten beri Kocaeli'den Türkiye'ye</span>
<h1>Hayatınıza <span>hız</span> katan fiber altyapı.</h1>
<p>Planlamadan saha kurulumuna, ek ve OTDR testinden bakım-onarıma kadar telekomünikasyon altyapınızı uçtan uca kuruyoruz.</p>
<div class="btn-row"><a class="btn btn--primary" href="/iletisim.html">Teklif İsteyin</a><a class="btn btn--ghost" href="/hizmetler.html">Hizmetlerimizi İnceleyin</a></div>
</div>
</section>

<section class="stats"><div class="container">
<div class="stat"><strong>1985</strong><span>Kuruluş yılı, Kocaeli</span></div>
<div class="stat"><strong>40+ yıl</strong><span>Sektör deneyimi</span></div>
<div class="stat"><strong>9</strong><span>Uzmanlık alanı</span></div>
<div class="stat"><strong>3 ISO</strong><span>Yönetim sistemi belgesi</span></div>
</div></section>

<section class="section"><div class="container split">
<div class="stack">
<div><span class="eyebrow">Kurumsal</span><h2 class="h2">Bakırdan fibere, kırk yılı aşkın tecrübe.</h2></div>
<p class="lead">Yıltem Telekom, 1985 yılında Kocaeli genelinde Türk Telekom'un altyapı ve kablolama projeleriyle sektöre adım attı. Makine parkurumuzu ve işçiliğimizi sürekli yenileyerek, düzenli eğitim ve iç denetimlerle projeleri zamanında ve taahhüt edilen kalitede teslim ediyoruz.</p>
<ol class="timeline">
<li><span class="year">1985</span><div><h3>Sektöre giriş</h3><p>Türk Telekom için bakır ve koaksiyel kablo ile altyapı projeleri.</p></div></li>
<li><span class="year">2000</span><div><h3>Fiber optiğe geçiş</h3><p>Fiber optik kablo tesisinde uzmanlaşma.</p></div></li>
<li><span class="year">2009</span><div><h3>Operatör ağları</h3><p>Superonline, Vodafone ve GSM operatörlerinin fiber ağ projeleri.</p></div></li>
</ol>
<a class="link-arrow" href="/kurumsal.html">Hakkımızda daha fazlası →</a>
</div>
<img class="rounded-img" src="/assets/img/ag-grafik.svg" alt="" loading="lazy" style="aspect-ratio:1/1">
</div></section>

<section class="section section--soft"><div class="container stack" style="gap:48px">
<div class="row-between"><div><span class="eyebrow">Hizmetlerimiz</span><h2 class="h2">Altyapının her aşamasında yanınızdayız.</h2></div><a class="link-arrow" href="/hizmetler.html">Tüm hizmetleri inceleyin →</a></div>
<div class="grid">{svc_cards}</div>
</div></section>

<section class="section"><div class="container">
<div class="band band--img"><div><span class="eyebrow">Kalite ve sertifikalar</span><h2 class="h2">Eğitim, iç denetim ve belgelenmiş kalite.</h2><p>ISO 9001 Kalite, ISO 14001 Çevre ve ISO 45001 İş Sağlığı ve Güvenliği yönetim sistemleri.</p></div>
<a class="btn btn--primary" href="/sertifikalar.html">Sertifikaları Görüntüle</a></div>
</div></section>

<section class="section" style="padding-top:0"><div class="container stack" style="gap:32px">
<div class="row-between"><h2 class="h2">Sahadan kareler</h2><a class="link-arrow" href="/galeri.html">Tüm galeri →</a></div>
<div class="grid grid--4">{home_gal}</div>
</div></section>
''' + cta('Projenizi konuşalım.', 'Bize ulaşın, ihtiyacınıza uygun çözümü birlikte belirleyelim.') + FOOTER)

# ---------- Kurumsal ----------
goals = ['Çevre ve iş sağlığı risklerini analiz ederek kaynağında önlemek', 'Çevrenin korunmasını ve kirliliğin önlenmesini sağlamak',
         'Kalite, çevre, iş sağlığı ve güvenliği sistemlerini sürekli iyileştirmek', 'Eğitim ihtiyaçlarını belirleyip çalışanlarımızı eğitmek',
         'Uygun çalışma ortamı için teknolojik gelişmeleri takip etmek', 'İnsan ve çevre sağlığına uygun malzeme ve ekipman seçmek',
         'Doğal kaynakları verimli kullanmak, geri dönüşümü desteklemek', 'Politikalarımızı düzenli olarak gözden geçirmek']
goal_li = ''.join(f'<li>{CHECK}<span>{g}</span></li>' for g in goals)
write('kurumsal.html', head('Kurumsal – Yıltem Telekom', "Yıltem Telekom'un hikâyesi, hedefleri, vizyonu ve misyonu.") + header('kurumsal') +
      page_hero('Kurumsal', 'Kurumsal', "1985'ten bu yana Kocaeli merkezli, Türkiye genelinde telekomünikasyon altyapısı kuruyoruz.", None,
                '\n<div class="chips"><a href="#hakkimizda">Hakkımızda</a><a href="#hedefler">Hedeflerimiz</a><a href="#vizyon">Vizyon ve Misyon</a></div>') + f'''
<section id="hakkimizda" class="section"><div class="container split" style="align-items:flex-start">
<div class="stack">
<div><span class="eyebrow">Hakkımızda</span><h2 class="h2">Kırk yılı aşkın altyapı tecrübesi.</h2></div>
<p class="lead">Yıltem Telekom, 1985 yılında Kocaeli genelinde Türk Telekom'un altyapı ve kablolama projeleriyle sektöre adım attı. İlk yıllarda bakır ve koaksiyel kablo ile çalışan firmamız, 2000'li yıllardan itibaren fiber optik kablo tesisinde uzmanlaştı.</p>
<p class="lead">2009'dan bu yana Superonline, Vodafone ve diğer GSM operatörlerinin şehir içi ve şehirlerarası fiber ağ projelerinde yer alıyoruz. Altyapı tesisi, kablo çekimi, ek, OTDR testi, sonlandırma ve bakım-onarım işlerini kendi ekibimiz ve makine parkurumuzla yürütüyoruz.</p>
<p class="lead">Makine parkurumuzu ve işçiliğimizi sürekli yeniliyor; eğitim ve iç denetimlerle projeleri zamanında ve taahhüt edilen kalitede teslim ediyoruz.</p>
</div>
<div class="fact-panel">
<span class="fact-panel__label">Kuruluş</span>
<strong class="fact-panel__big">1985</strong>
<p>Kocaeli'den Türkiye geneline telekomünikasyon altyapısı.</p>
<dl>
<div><dt>40+ yıl</dt><dd>Sektör deneyimi</dd></div>
<div><dt>9</dt><dd>Uzmanlık alanı</dd></div>
<div><dt>3 ISO</dt><dd>Yönetim sistemi belgesi</dd></div>
</dl>
</div>
</div></section>

<section class="section section--soft"><div class="container stack" style="gap:32px">
<h2 class="h2">Yolculuğumuz</h2>
<ol class="steps">
<li><span class="card__no">1985</span><h3>Sektöre giriş</h3><p>Türk Telekom için bakır ve koaksiyel kablo ile altyapı ve kablolama projeleri.</p></li>
<li><span class="card__no">2000</span><h3>Fiber optiğe geçiş</h3><p>Fiber optik kablo tesisinde uzmanlaşma ve Türk Telekom projeleri.</p></li>
<li><span class="card__no">2009</span><h3>Operatör ağları</h3><p>Superonline, Vodafone ve GSM operatörlerinin şehir içi ve şehirlerarası fiber ağları.</p></li>
<li><span class="card__no">Bugün</span><h3>Uçtan uca altyapı</h3><p>Planlamadan bakıma 9 uzmanlık alanında Türkiye genelinde hizmet.</p></li>
</ol>
</div></section>

<section id="hedefler" class="section"><div class="container stack" style="gap:36px">
<div style="max-width:760px"><span class="eyebrow">Hedeflerimiz</span><h2 class="h2">Kaliteli, çevreye duyarlı ve zamanında.</h2><p class="lead" style="margin-top:16px">Temel hedefimiz; projeleri uluslararası standartlara ve mevzuata uygun, kaliteli ve çevreye duyarlı biçimde, süresinde tamamlamaktır.</p></div>
<h3 style="font-size:22px">Yönetim sistemimizin amacı</h3>
<ul class="checks">{goal_li}</ul>
<p class="lead" style="background:var(--soft);border-radius:14px;padding:24px 28px"><strong style="color:var(--ink)">Çalışanlarımızın rolü:</strong> Sağlıklı, güvenli ve çevreye duyarlı bir çalışma kültürü oluşturmak ve sürdürmek.</p>
</div></section>

<section id="vizyon" class="section section--dark"><div class="container grid">
<article class="vm"><span class="eyebrow">Vizyonumuz</span><h2 style="font-size:30px">Güçlü ve güvenilir bir çözüm ortağı.</h2><p>Hızlı ve güncel çözümler sunarak Türkiye ve dünya pazarındaki payımızı artırmak, sektördeki liderliğimizi pekiştirmek ve uluslararası alanda tanınan bir marka olmak. Bunun için yenilikçi teknolojileri takip ediyor, Ar-Ge'ye yatırım yapıyoruz.</p></article>
<article class="vm"><span class="eyebrow">Misyonumuz</span><h2 style="font-size:30px">Kusursuz ve zamanında teslim.</h2><p>Üstlendiğimiz tüm işleri uluslararası standartlara uygun, kusursuz ve zamanında teslim ederek müşteri memnuniyetini en üst düzeyde tutmak; iş sağlığı ve güvenliği, çevre duyarlılığı, eğitim ve iç denetimlerle sürekli gelişmek.</p></article>
</div></section>
''' + cta('Altyapı projeniz için birlikte çalışalım.', 'Keşiften teslime tek ekip.', top=True) + FOOTER)

# ---------- Hizmetler ----------
svc_img_cards = ''.join(f'''<article class="card" id="hizmet-{i+1}"><div class="card__art"><span>{icon(i)}</span></div><div class="card__body"><span class="card__no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="/iletisim.html">Teklif isteyin →</a></div></article>''' for i, (t, d, img) in enumerate(SERVICES))
steps = [('Keşif ve survey', 'Saha incelemesi ve güzergâh tespiti.'), ('Proje ve izinler', 'Projelendirme ve geçiş hakkı süreçleri.'),
         ('Uygulama', 'Yeraltı, havai ve yatay sondaj ile tesis.'), ('Test ve teslim', 'Ek, sonlandırma ve OTDR ölçümleri.'),
         ('Bakım ve onarım', 'Altyapının düzenli bakımı ve arıza onarımı.')]
steps_li = ''.join(f'<li><span class="dot">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps))
write('hizmetler.html', head('Hizmetlerimiz – Yıltem Telekom', 'Planlama, fiber optik kablo tesisi, ek ve OTDR test, yatay sondaj, bakım ve onarım hizmetleri.') + header('hizmetler') +
      page_hero('Hizmetlerimiz', 'Hizmetlerimiz', 'Telekomünikasyon altyapısının planlamasından son kullanıcıya bağlantısına, test ve bakımına kadar 9 uzmanlık alanında hizmet veriyoruz.') + f'''
<section class="section"><div class="container grid">{svc_img_cards}</div></section>
<section class="section section--soft"><div class="container stack" style="gap:36px">
<div style="max-width:640px"><span class="eyebrow">Nasıl çalışıyoruz</span><h2 class="h2">Keşiften bakıma tek ekip.</h2></div>
<ol class="steps">{steps_li}</ol>
</div></section>
''' + cta('Projeniz için keşif planlayalım.', 'Bize ulaşın, ihtiyacınıza uygun çözümü birlikte belirleyelim.') + FOOTER)

# ---------- Sertifikalar ----------
certs = [('ISO 9001', 'Kalite Yönetim Sistemi', 'Projelerin standartlara uygun ve tutarlı kalitede yürütülmesi.'),
         ('ISO 14001', 'Çevre Yönetim Sistemi', 'Çevrenin korunması ve kirliliğin önlenmesi.'),
         ('ISO 45001', 'İş Sağlığı ve Güvenliği Yönetim Sistemi', 'Saha risklerinin kaynağında önlenmesi ve güvenli çalışma.')]
cert_cards = ''.join(f'''<article class="card"><div class="cert__img"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="5"/><path d="m9 13.5-1.5 7.5 4.5-2.5 4.5 2.5L15 13.5"/></svg>{c} belgesi</div><div class="card__body"><span class="cert__code">{c}</span><h3>{t}</h3><p>{d}</p></div></article>''' for c, t, d in certs)
write('sertifikalar.html', head('Sertifikalarımız – Yıltem Telekom', 'ISO 9001, ISO 14001 ve ISO 45001 yönetim sistemi belgelerimiz.') + header('sertifikalar') +
      page_hero('Sertifikalarımız', 'Sertifikalarımız', 'Kalite, çevre ile iş sağlığı ve güvenliği yönetim sistemlerimiz uluslararası standartlarla belgelidir.') + f'''
<section class="section"><div class="container grid">{cert_cards}</div></section>
<section class="section section--soft"><div class="container split">
<div class="stack"><h2 class="h2">Belgeler sürekli iyileştirmenin parçası.</h2><p class="lead">Eğitim ihtiyaçlarını düzenli olarak belirliyor, iç denetimler yapıyor ve politikalarımızı periyodik olarak gözden geçiriyoruz.</p></div>
<div><a class="btn btn--navy" href="/kurumsal.html#hedefler">Hedeflerimizi İnceleyin</a></div>
</div></section>
''' + FOOTER)

# ---------- Galeri ----------
cats = [('tumu', 'Tümü'), ('kazi', 'Kazı ve tesis'), ('menhol', 'Menhol ve saha'), ('ek', 'Ek ve test'), ('bina', 'Bina içi tesis')]
filters = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "tumu" else "false"}">{l}</button>' for k, l in cats)
figs = ''.join(f'<figure data-cat="{c}"><button type="button" aria-label="Büyüt: {a}"><img src="/assets/img/{f}" alt="{a}" loading="lazy"></button><figcaption>{cl}</figcaption></figure>' for f, c, cl, a in GALLERY)
write('galeri.html', head('Foto Galeri – Yıltem Telekom', 'Sahadaki ekiplerimizden ve projelerimizden fotoğraflar.') + header('galeri') +
      page_hero('Foto Galeri', 'Foto Galeri', 'Sahadaki ekiplerimizden ve tamamladığımız projelerden kareler.') + f'''
<section class="section" style="padding-top:64px"><div class="container stack" style="gap:28px">
<div class="filters" role="group" aria-label="Kategori filtresi">{filters}</div>
<div class="gallery">{figs}</div>
</div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Fotoğraf"><button type="button" aria-label="Kapat">×</button><img src="" alt=""></div>
''' + FOOTER)

# ---------- Blog ----------
write('blog.html', head('Blog – Yıltem Telekom', 'Fiber optik ve telekomünikasyon altyapısı üzerine yazılar.') + header('blog') +
      page_hero('Blog', 'Blog', 'Fiber optik ve telekomünikasyon altyapısı üzerine yazılar.') + '''
<section class="section" style="padding-top:72px"><div class="container stack" style="gap:32px">
<a class="post-card" href="/blog/fiber-nedir.html"><img src="/assets/img/fiber-yakin.jpg" alt="Yakından fiber optik lifler" loading="lazy"><div><span class="meta">20 Ağustos 2024 · Fiber Optik</span><h2 class="h2" style="font-size:32px">Fiber Nedir? Neden Önemlidir?</h2><p>Fiber, veriyi optik kablolar üzerinden ışıkla taşıyan yüksek hızlı bir internet teknolojisidir. Bakır kablolara göre neden daha hızlı ve güvenilir olduğunu anlatıyoruz.</p><span class="link-arrow" style="color:var(--orange-text)">Yazıyı okuyun →</span></div></a>
</div></section>
''' + FOOTER)

os.makedirs(os.path.join(OUT, 'blog'), exist_ok=True)
write('blog/fiber-nedir.html', head('Fiber Nedir? Neden Önemlidir? – Yıltem Telekom Blog', 'Fiber optik internetin ne olduğu, bakırdan farkı ve neden önemli olduğu.') + header('blog') + '''
<article class="article">
<nav class="crumbs" aria-label="Konum"><a href="/">Anasayfa</a> / <a href="/blog.html">Blog</a> / Fiber Nedir?</nav>
<span class="meta">20 Ağustos 2024 · Fiber Optik</span>
<h1>Fiber Nedir? Neden Önemlidir?</h1>
<img class="rounded-img" src="/assets/img/fiber-mavi.jpg" alt="Işık taşıyan mavi fiber optik lifler" style="aspect-ratio:16/9">
<p>Fiber, veriyi optik kablolar içindeki ince cam veya plastik lifler aracılığıyla ışık sinyalleri olarak taşıyan yüksek hızlı bir iletişim teknolojisidir. Veriyi neredeyse ışık hızında ileten fiber, geleneksel bakır kablolara göre çok daha hızlı ve güvenilirdir.</p>
<h2>Bakırdan farkı ne?</h2>
<p>Bakır kablolar veriyi elektrik sinyaliyle taşır; mesafe uzadıkça sinyal zayıflar ve elektromanyetik parazitten etkilenir. Fiber optik kablolarda ise sinyal ışıkla taşındığı için kayıp çok daha düşüktür ve parazitten etkilenmez.</p>
<h2>Neden önemli?</h2>
<ul>
<li>Yüksek bant genişliği: video, bulut ve akıllı şehir uygulamaları için gereken kapasiteyi sağlar.</li>
<li>Uzun mesafe: şehirlerarası ağlarda sinyal kaybı düşüktür.</li>
<li>Güvenilirlik: hava koşulları ve elektriksel parazitten daha az etkilenir.</li>
<li>Geleceğe hazırlık: aynı altyapı ileride daha yüksek hızlara taşınabilir.</li>
</ul>
<h2>Doğru kurulum fark yaratır</h2>
<p>Fiberin performansı, kablonun nasıl serildiğine, eklerin ne kadar özenle yapıldığına ve OTDR testleriyle doğrulanmasına bağlıdır. Yıltem Telekom olarak planlamadan test ve bakıma kadar her aşamayı kendi ekibimizle yürütüyoruz.</p>
<div class="band" style="padding:32px;margin-top:12px"><div><h2 style="font-size:24px;margin:0">Fiber altyapı projeniz mi var?</h2></div><a class="btn btn--primary" href="/iletisim.html">Bize Ulaşın</a></div>
<a class="link-arrow" href="/blog.html">← Tüm yazılar</a>
</article>
''' + FOOTER)

# ---------- İletişim ----------
ICON = lambda p: f'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
write('iletisim.html', head('İletişim – Yıltem Telekom', 'Yıltem Telekom iletişim bilgileri, adres ve teklif formu.') + header('iletisim') +
      page_hero('İletişim', 'İletişim', 'Projeniz, teklif talebiniz veya sorularınız için bize ulaşın.') + f'''
<section class="section" style="padding-top:72px;padding-bottom:32px"><div class="container info-cards">
<a class="info-card" href="tel:+902623251550">{ICON('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>')}<strong>Telefon</strong><span>+90 262 325 15 50</span></a>
<div class="info-card">{ICON('<rect x="6" y="2" width="12" height="7"/><rect x="3" y="9" width="18" height="10" rx="2"/><path d="M7 19v3h10v-3"/>')}<strong>Faks</strong><span>+90 262 325 15 52</span></div>
<a class="info-card" href="mailto:info@yiltemtelekom.com">{ICON('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>')}<strong>E-posta</strong><span>info@yiltemtelekom.com</span></a>
<div class="info-card">{ICON('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>')}<strong>Adres</strong><span>Alikahya Fatih Mh. Seymen Cd. Muhabbet Sk. Birlik İş Merkezi Kat:2 No:2/A1, İzmit / Kocaeli</span></div>
</div></section>
<section class="section" style="padding-top:0"><div class="container split" style="align-items:stretch">
<form class="form" data-mailto="info@yiltemtelekom.com">
<h2 style="font-size:26px">Teklif ve bilgi formu</h2>
<div class="row"><label>Ad Soyad<input name="Ad Soyad" type="text" autocomplete="name" required></label><label>Firma<input name="Firma" type="text" autocomplete="organization"></label></div>
<div class="row"><label>Telefon<input name="Telefon" type="tel" autocomplete="tel" required></label><label>E-posta<input name="E-posta" type="email" autocomplete="email"></label></div>
<label>İlgilendiğiniz hizmet<select name="Hizmet"><option>Planlama ve projelendirme</option><option>Fiber optik kablo tesisi</option><option>Ek, sonlandırma ve OTDR test</option><option>Yatay sondaj geçişi</option><option>Bakım ve onarım</option><option>Diğer</option></select></label>
<label>Mesajınız<textarea name="Mesaj" rows="5" required></textarea></label>
<button class="btn btn--navy" type="submit">Gönder</button>
<p class="form-note">Gönder'e bastığınızda bilgileriniz e-posta uygulamanızda hazır bir mesaj olarak açılır.</p>
</form>
<iframe class="map" title="Yıltem Telekom konumu" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=40.7755,29.9760&z=16&output=embed"></iframe>
</div></section>
''' + FOOTER)

# ---------- 404 ----------
write('404.html', head('Sayfa bulunamadı – Yıltem Telekom', 'Aradığınız sayfa bulunamadı.') + header('') + '''
<section class="section"><div class="container stack" style="align-items:flex-start;min-height:40vh;justify-content:center">
<span class="eyebrow">404</span><h1 class="h2">Aradığınız sayfa bulunamadı.</h1><p class="lead">Sayfa taşınmış ya da kaldırılmış olabilir.</p>
<a class="btn btn--navy" href="/">Anasayfaya dön</a>
</div></section>
''' + FOOTER)
print('ok')
