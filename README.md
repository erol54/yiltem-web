# Yıltem Telekom web sitesi

yiltemtelekom.com için statik web sitesi. Herhangi bir derleme adımı yok: düz HTML, CSS ve biraz JavaScript.

## Yapı

- `index.html`, `kurumsal.html`, `hizmetler.html`, `sertifikalar.html`, `galeri.html`, `blog.html`, `blog/fiber-nedir.html`, `e-katalog.html`, `iletisim.html`, `404.html`: Türkçe sayfalar
- `en/`, `de/`: aynı sayfaların İngilizce ve Almanca sürümleri
- `assets/katalog/`: dijital katalog sayfa görselleri (tr, en, de) ve indirilebilir PDF'ler
- `assets/css/style.css`: tüm stiller (marka renkleri en üstteki `:root` içinde)
- `assets/js/main.js`: mobil menü, galeri filtresi ve büyütme, teklif formu
- `assets/img/`: logo, favicon ve fotoğraflar
- `_redirects`: eski WordPress adreslerini yeni sayfalara yönlendirir (Cloudflare Pages)
- `tools/build.py`: tüm dillerdeki sayfaları ortak üst menü ve alt bilgiyle yeniden üretir
- `tools/de.json`: Almanca çeviriler (İngilizce metin → Almanca)

## Düzenleme

Metinler `tools/build.py` içinde `T('Türkçe', 'English')` biçimindedir; Almancası `tools/de.json` dosyasındadır. Bir İngilizce metni değiştirirseniz Almanca karşılığını da `de.json`'a ekleyin (eksik olanlar çalıştırınca `tools/de-missing.json` dosyasına yazılır). Ardından:

```
python3 tools/build.py
```

Bu komut tüm `.html` dosyalarını yeniden yazar. HTML dosyalarını doğrudan da düzenleyebilirsiniz, ama o zaman betiği bir daha çalıştırmayın ya da aynı değişikliği betiğe de işleyin.

## Yayın (Cloudflare)

Site Cloudflare Workers üzerinde statik varlık (static assets) olarak yayınlanır. Ayarlar `wrangler.jsonc` dosyasında; yayına girmeyecek dosyalar `.assetsignore` içinde.

- Build command: boş
- Deploy command: `npx wrangler deploy`

`main` dalına yapılan her push siteyi otomatik olarak yeniden yayınlar.

## Açık işler

- Sertifika görselleri (ISO 9001, 14001, 45001) eklenecek
- Almanca ve İngilizce metinler bir ana dil konuşanına okutulmalı
- Teklif formu şimdilik e-posta taslağı açıyor; istenirse Cloudflare Pages Functions ile doğrudan gönderim eklenebilir
