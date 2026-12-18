# Grid Studio yasal sayfalarını üretir: python yap.py  (içerik aşağıda; sayfalar depo köküne yazılır)
import html, pathlib, re

KOK = pathlib.Path(__file__).parent
TARIH_TR = "18 Aralık 2026"
TARIH_EN = "December 18, 2026"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
G_GIZLILIK = "https://policies.google.com/privacy"
G_ORTAK = "https://policies.google.com/technologies/partner-sites"
G_ADMOB = "https://developers.google.com/admob/ios/privacy/data-disclosure"
URL = "https://vergil35.github.io/grid-studio-yasal/"

STIL = """
:root{--bg:#f6f7f5;--fg:#16181b;--soluk:#5f656c;--vurgu:#0f7a5c;--cizgi:#d8dcd8}
@media (prefers-color-scheme:dark){:root{--bg:#0b0c0e;--fg:#e9ece8;--soluk:#9aa19c;--vurgu:#5fd3a8;--cizgi:#2a2e2c}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif}
main{max-width:720px;margin:0 auto;padding:32px 16px 64px}
h1{font-size:1.9em;margin:.2em 0}h2{font-size:1.2em;margin-top:1.8em;color:var(--vurgu)}
a{color:var(--vurgu)}.ust{font-size:.9em;color:var(--soluk)}nav{margin-bottom:24px;font-size:.95em}
nav a{margin-right:14px}li{margin:.3em 0}footer{margin-top:48px;border-top:1px solid var(--cizgi);padding-top:12px;font-size:.85em;color:var(--soluk)}
"""

def sayfa(dosya, dil, baslik, govde):
    nav_tr = '<a href="index.html">Grid Studio</a><a href="gizlilik.html">Gizlilik</a><a href="sartlar.html">Kullanım şartları</a><a href="privacy.html">English</a>'
    nav_en = '<a href="index.html">Grid Studio</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms of Use</a><a href="gizlilik.html">Türkçe</a>'
    nav = nav_tr if dil == "tr" else nav_en
    (KOK / dosya).write_text(f"""<!doctype html>
<html lang="{dil}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(baslik)} · Grid Studio</title><style>{STIL}</style></head>
<body><main><nav>{nav}</nav>
{govde}
<footer>Grid Studio · Vergil35</footer></main></body></html>
""", encoding="utf-8")

def bolumler(liste):
    out = []
    for h, icerik in liste:
        out.append(f"<h2>{h}</h2>")
        for p in icerik:
            if isinstance(p, list):
                out.append("<ul>" + "".join(f"<li>{x}</li>" for x in p) + "</ul>")
            else:
                out.append(f"<p>{p}</p>")
    return "\n".join(out)

def a(u, metin=None):
    return f'<a href="{u}">{metin or u}</a>'

PRO_TR = "reklamsız kullanım, sınırsız dışa aktarma, baskı ve PDF, boya adları ve rengin resimde geçtiği yerler, üst üste filtre, nesne çıkarma, projektör, ışık masası, zaman atlamalı video ve toplu işlem"
PRO_EN = "ad-free use, unlimited exports, printing and PDF, paint names and where each colour appears in the picture, stacked filters, object extraction, projector, light box, time-lapse video and batch processing"

# ---------------- Gizlilik (TR) ----------------
GIZLILIK_TR = [
    ("Fotoğrafların cihazından çıkmaz", ["Grid Studio'da hesap, kayıt ya da sunucu yoktur. Açtığın fotoğraflar, PDF'ler, projeler, ızgara ayarları, paletler ve ilerleme kayıtları yalnız senin cihazında saklanır; bize ya da başka bir sunucuya gönderilmez. Biz senin hakkında hiçbir kişisel veri toplamayız.", [
        "Kamera ve fotoğraf arşivi izinleri yalnız senin seçtiğin görseli açmak ve dışa aktardığın dosyayı kaydetmek için kullanılır.",
        "Orijinal fotoğrafın değiştirilmez. Dışa aktarılan dosyalardan konum (GPS) bilgisi varsayılan olarak silinir.",
        "Uygulamayı sildiğinde tüm proje verileri de silinir.",
    ]]),
    ("Reklamlar (Google AdMob)", [
        "Ücretsiz sürümde günün ilk 3 kaydetme veya paylaşmasında, kayıttan önce kısa ve geçilebilir bir geçiş reklamı gösterilebilir (uygulamayı kurduğun gün gösterilmez; iki reklam arasında en az 1 dakika olur). Günlük hakkın bitince, istersen kısa bir ödüllü reklam izleyerek resmi hemen kaydedebilirsin. Reklamlar yalnız kaydetme ve paylaşma sırasında gösterilir. Pro sahiplerine hiç reklam gösterilmez.",
        "Reklamları Google AdMob sunar. Reklamlar kişiselleştirilmemiş olarak istenir ve uygulama seni başka şirketlerin uygulama ve sitelerinde izlemek için izin istemez (App Tracking Transparency kullanılmaz). Reklam gösterilirken Google'ın Mobil Reklamlar SDK'sı, reklamı sunmak, ölçmek, kötüye kullanımı önlemek ve hataları gidermek için şu bilgileri toplayabilir:",
        [
            "Cihaz tanımlayıcıları (ör. uygulamaya özel tanımlayıcı; reklam tanımlayıcısı izinsiz kullanılmaz),",
            "IP adresinden çıkarılan yaklaşık (kaba) konum,",
            "reklam verileri ve reklamla etkileşim (gösterilen reklam, dokunma, izleme),",
            "teşhis verileri (çökme kayıtları, performans bilgisi).",
        ],
        f"Bu veriler Google tarafından işlenir ve bize kişisel olarak ulaşmaz. Ayrıntılar: Google Gizlilik Politikası {a(G_GIZLILIK)}, Google'ın iş ortağı uygulamalardan gelen bilgileri nasıl kullandığı {a(G_ORTAK)}, Google Mobil Reklamlar SDK'sı veri beyanı {a(G_ADMOB)}.",
    ]),
    ("Satın almalar", ["Grid Studio Pro (aylık ya da yıllık abonelik veya tek seferlik ömür boyu satın alma) Apple App Store üzerinden satın alınır. Ödeme bilgilerini biz görmeyiz ve saklamayız. Satın almanın geçerli olup olmadığı cihazında, mağazaya sorularak kontrol edilir. Apple'ın bu işlemlerde işlediği bilgiler Apple'ın gizlilik politikasına tabidir."]),
    ("Çocuklar", ["Uygulama kimseden, çocuklar dahil, kişisel veri toplamaz. Reklamlar kişiselleştirilmemiş olarak istenir."]),
    ("Değişiklikler", ["Bu politika değişirse güncel metin bu sayfada yayımlanır ve tarih yenilenir."]),
    ("İletişim", ["Sorular ve hata bildirimleri için App Store'daki uygulama sayfasında yer alan geliştirici bağlantılarını kullanabilirsin."]),
]

# ---------------- Kullanım şartları (TR) ----------------
SARTLAR_TR = [
    ("Uygulama", ["Grid Studio; ressamlar ve çizerler için fotoğrafı ya da tuvali kusursuz kare ızgaraya böler, renk paleti çıkarır, kare kare çalışmayı ve aktarmayı kolaylaştırır. Uygulamayı kullanarak bu şartları kabul etmiş olursun."]),
    ("Ücretsiz kullanım", ["Izgara, ölçü, palet ve kare kare çalışma ücretsizdir. Ücretsiz sürümde günde 3 dışa aktarma hakkı vardır; kayıtlardan önce kısa bir reklam gösterilebilir; hak bitince istersen bir ödüllü reklam izleyerek kaydetmeye devam edebilirsin."]),
    ("Grid Studio Pro", [[
        f"Pro şunları açar: {PRO_TR}.",
        "Seçenekler: aylık abonelik, yıllık abonelik ve tek seferlik ömür boyu satın alma. Güncel fiyat satın almadan önce uygulamada mağazadan okunarak gösterilir.",
        "Yıllık abonelikte yeni abonelere 7 günlük ücretsiz deneme sunulabilir. Deneme bitmeden iptal edersen ücret alınmaz. Deneme hakkı abonelik grubu başına bir kezdir.",
        "Ödeme, satın almayı onayladığında Apple Kimliği hesabından alınır.",
        "Abonelik, dönem bitiminden en az 24 saat önce iptal edilmezse aynı süre ve fiyatla kendiliğinden yenilenir; yenileme ücreti dönem bitiminden önceki 24 saat içinde alınır.",
        "Aboneliği iOS'ta Ayarlar > Apple Kimliği > Abonelikler bölümünden yönetebilir ve iptal edebilirsin. İptal, mevcut dönemin sonunda geçerli olur.",
        "Ömür boyu satın alma bir kez ödenir, yenilenmez.",
        "İadeler Apple'ın kurallarına göre, Apple üzerinden yapılır.",
        "Satın alımlarını başka bir cihazda \"Satın alımları geri yükle\" ile geri yükleyebilirsin.",
    ]]),
    ("Senin içeriğin", ["Açtığın fotoğrafların ve ürettiğin çalışmaların hakları sana (ya da asıl sahibine) aittir. Kullandığın görseli kullanma hakkın olduğundan emin olmak senin sorumluluğundadır."]),
    ("Sorumluluk", ["Uygulama olduğu gibi sunulur. Ölçülerin doğru olması için özen gösteririz; baskıda gerçek boyut için yazıcı ayarının %100 (gerçek boyut) olması gerekir."]),
    ("Apple kullanıcıları", [f"iOS'ta Apple'ın standart son kullanıcı lisans sözleşmesi (EULA) de geçerlidir: {a(EULA)}"]),
    ("Değişiklikler ve iletişim", ["Şartlar değişirse güncel metin bu sayfada yayımlanır. Sorular için App Store'daki uygulama sayfasında yer alan geliştirici bağlantılarını kullanabilirsin."]),
]

PRIVACY_EN = [
    ("Your photos never leave your device", ["Grid Studio has no accounts, sign-up or servers. Photos, PDFs, projects, grid settings, palettes and progress you create are stored only on your device and are never uploaded to us or any other server. We collect no personal data about you.", [
        "Camera and photo library access is used only to open the image you pick and to save files you export.",
        "Your original photo is never modified. Location (GPS) metadata is removed from exports by default.",
        "Deleting the app deletes all project data.",
    ]]),
    ("Ads (Google AdMob)", [
        "In the free version, a short skippable interstitial ad may be shown before your first 3 saves or shares of the day (never on the day you install the app, and at least 1 minute apart). When your daily exports run out you can choose to watch a short rewarded ad to save the image right away. Ads are shown only while saving or sharing. Pro owners never see ads.",
        "Ads are served by Google AdMob. Ads are requested as non-personalised, and the app never asks permission to track you across other companies' apps and websites (App Tracking Transparency is not used). While an ad is shown, the Google Mobile Ads SDK may collect the following to deliver and measure ads, prevent fraud and fix problems:",
        [
            "device identifiers (e.g. an app-scoped identifier; the advertising identifier is not used without permission),",
            "approximate (coarse) location derived from the IP address,",
            "advertising data and ad interactions (ads shown, taps, views),",
            "diagnostics (crash logs, performance data).",
        ],
        f"This data is processed by Google and never reaches us personally. Details: Google Privacy Policy {a(G_GIZLILIK)}, how Google uses information from partner apps {a(G_ORTAK)}, Google Mobile Ads SDK data disclosure {a(G_ADMOB)}.",
    ]),
    ("Purchases", ["Grid Studio Pro (monthly or yearly subscription, or a one-time lifetime purchase) is bought through the Apple App Store. We never see or store your payment details. Purchase status is checked on your device with the store. Information Apple processes is covered by Apple's privacy policy."]),
    ("Children", ["The app collects no personal data from anyone, including children. Ads are requested as non-personalised."]),
    ("Changes", ["If this policy changes, the updated text is published on this page with a new date."]),
    ("Contact", ["For questions or bug reports, please use the developer links on the app's App Store page."]),
]

TERMS_EN = [
    ("The app", ["Grid Studio divides a photo or canvas into a perfect square grid for painters and artists, extracts colour palettes and helps you work and transfer square by square. By using the app you accept these terms."]),
    ("Free use", ["Grids, measurements, palettes and square-by-square work are free. The free version includes 3 exports per day, and a short ad may be shown before those saves; after that you can choose to watch a rewarded ad to keep saving."]),
    ("Grid Studio Pro", [[
        f"Pro unlocks {PRO_EN}.",
        "Options: monthly subscription, yearly subscription and a one-time lifetime purchase. The current price is read from the store and shown in the app before you buy.",
        "New subscribers to the yearly plan may get a 7-day free trial. Cancel before the trial ends and you will not be charged. The trial is available once per subscription group.",
        "Payment is charged to your Apple ID account at confirmation of purchase.",
        "Subscriptions renew automatically for the same period and price unless cancelled at least 24 hours before the end of the current period; renewal is charged within 24 hours before the period ends.",
        "On iOS, manage or cancel your subscription in Settings > Apple ID > Subscriptions. Cancellation takes effect at the end of the current period.",
        "The lifetime purchase is paid once and does not renew.",
        "Refunds are handled by Apple under its rules.",
        "You can restore purchases on another device with \"Restore purchases\".",
    ]]),
    ("Your content", ["Rights to the photos you open and the work you create belong to you (or their original owner). Making sure you may use an image is your responsibility."]),
    ("Disclaimer", ["The app is provided as is. We take care that measurements are accurate; for true size when printing, set your printer to 100% (actual size)."]),
    ("Apple users", [f"On iOS, Apple's standard End User License Agreement (EULA) also applies: {a(EULA)}"]),
    ("Changes and contact", ["If these terms change, the updated text is published on this page. For questions, please use the developer links on the app's App Store page."]),
]

sayfa("gizlilik.html", "tr", "Gizlilik Politikası",
      f"<h1>Gizlilik Politikası</h1><p class=ust>Son güncelleme: {TARIH_TR}</p><p>Grid Studio, fotoğrafını cihazında, internetsiz kareye bölmen için hazırlandı. Seni tanımak, izlemek ya da hakkında bilgi satmak gibi bir amacımız yok.</p>" + bolumler(GIZLILIK_TR))
sayfa("sartlar.html", "tr", "Kullanım Şartları",
      f"<h1>Kullanım Şartları</h1><p class=ust>Son güncelleme: {TARIH_TR}</p>" + bolumler(SARTLAR_TR))
sayfa("privacy.html", "en", "Privacy Policy",
      f"<h1>Privacy Policy</h1><p class=ust>Last updated: {TARIH_EN}</p><p>Grid Studio is made for dividing your photo into squares on your device, offline. We have no interest in identifying you, tracking you or selling information about you.</p>" + bolumler(PRIVACY_EN))
sayfa("terms.html", "en", "Terms of Use",
      f"<h1>Terms of Use</h1><p class=ust>Last updated: {TARIH_EN}</p>" + bolumler(TERMS_EN))
sayfa("index.html", "tr", "Grid Studio",
      "<h1>Grid Studio</h1><p>Fotoğrafını kusursuz kare ızgaraya böl; renk paleti, kare kare çalışma ve gerçek ölçülü baskı. Ressamlar için.</p>"
      "<p>Divide your photo into a perfect square grid: colour palettes, square-by-square work and true-to-size prints. For painters.</p>"
      "<ul><li><a href=\"gizlilik.html\">Gizlilik Politikası</a> · <a href=\"privacy.html\">Privacy Policy</a></li>"
      "<li><a href=\"sartlar.html\">Kullanım Şartları</a> · <a href=\"terms.html\">Terms of Use</a></li></ul>"
      "<h2>Destek / Support</h2>"
      "<p>Abonelik: iOS Ayarlar > Apple Kimliği > Abonelikler. Satın alımlarını uygulamada Grid Studio Pro ekranındaki \"Satın alımları geri yükle\" ile geri yükleyebilirsin. Sorular için App Store'daki uygulama sayfasında yer alan geliştirici bağlantılarını kullanabilirsin.</p>"
      "<p>Subscriptions: iOS Settings > Apple ID > Subscriptions. Restore purchases in the app with \"Restore purchases\" on the Grid Studio Pro screen. For questions, please use the developer links on the app's App Store page.</p>")

# Uygulamaya gömülebilecek markdown sürümleri
def md(baslik, tarih_satiri, giris, liste, url):
    out = [f"# {baslik}", "", tarih_satiri, "", f"Web: {url}", ""]
    if giris: out += [giris, ""]
    for h, icerik in liste:
        out += [f"## {h}", ""]
        for p in icerik:
            if isinstance(p, list):
                out += [f"- {re.sub('<[^>]+>', '', x)}" for x in p] + [""]
            else:
                out += [re.sub(r'<a href="([^"]+)">[^<]+</a>', r'\1', p), ""]
    return "\n".join(out)

(KOK / "gizlilik.md").write_text(md("Gizlilik Politikası", f"Son güncelleme: {TARIH_TR}", "Grid Studio, fotoğrafını cihazında, internetsiz kareye bölmen için hazırlandı. Seni tanımak, izlemek ya da hakkında bilgi satmak gibi bir amacımız yok.", GIZLILIK_TR, URL + "gizlilik.html"), encoding="utf-8")
(KOK / "sartlar.md").write_text(md("Kullanım Şartları", f"Son güncelleme: {TARIH_TR}", "", SARTLAR_TR, URL + "sartlar.html"), encoding="utf-8")
print("tamam")
