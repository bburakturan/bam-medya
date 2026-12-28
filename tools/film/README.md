# BAM film modeli
Reels filmleri: 1080x1920, 30 fps, antrasit zemin, tek vurgu rengi (sarı), kapanışta logo.
- `motor.py` ortak çizimler (masa, monitör, laptop, telefon, kişi), yazı, kapanış, kodlama. `ses.py` telifsiz müzik.
- `f01..f03` örnek filmler. Yeni film: birini kopyala, `sahne(c,t)` yaz, `calistir(sahne, e, vurus)` çağır (kapanış e. saniyede başlar, film e+4 sn sürer).
- Önizleme: `python3 fXX.py still` (still.png). Çıktı: `python3 fXX.py /tam/yol/film.mp4`.
- Gerekli: `pip install --break-system-packages cairocffi`
- Kural: bir fikir, bir nesne, 3-4 kısa cümle. Yazı x 90-990, y 250-720 arasında; sahne y 720-1550. Yazı ve nesne üst üste gelmez.
- Yayın sırası: `reels/kuyruk.json`
- Motor yardımcıları: `orta`, `zemin`, `cizgi`, `buyu`, `kilit`, `onay`, `sunucu`, `at`, `fall`, `eo`, `io`, `back`. Olumsuz durum rengi `KR`, nötr `GR`.

## GEÇERLİ STİL: ÇİZGİ FİLM (28 Aralık 2026'dan itibaren tüm filmler)
Yeni filmler `cizgi.py` ile yapılır; düz/sade stil (f01-f08) artık kullanılmaz. Örnekler: `f09`-`f16`.
- Nesneler karakterdir: yüzü, kolu, bacağı, duygusu vardır. `karakter(c,t,govde,w,h,renk,yuz,bak,kol,yuru,ayak,fy,o)`; hazır gövdeler: `g_laptop g_monitor g_telefon g_sunucu g_bulut g_virus g_disk`. Yeni nesne için kendi `g_...` gövdeni yaz.
- Yüzler: normal mutlu kizgin ezik saskin uykulu sinsi rahat. İnsan: `insan`, `insan2` (yorgun saskin mutlu merak kizgin sinsi).
- Hareket: `zipla` (düşüp ezilme), `ez` (squash/stretch), `patla`, `konfeti`, `duman`, `yildiz`, `uzuv` (kol/bacak).
- Mekânlar: `ofis masa sunucu_odasi sokak`. Yazı: `yazilar(c,t,[(an,[satır1,satır2],punto)],e)`; satır en fazla ~18 harf, sahne y 620'nin altında kalır.
- Hikâye: bir sorun, abartılı komik bir olay, çözüm. Şaka kimseyi küçük düşürmez. Ses: `calistir(..., efekt=[(an,"boing|pop|vin|dus|tik")])`.
- Bilinen çizgi film karakterleri, marka logoları ve gerçek kişiler çizilmez.

### Süre: yaklaşık 30 saniye
`calistir(..., ipucu=dict(baslik=[..2 satır..], madde=[3 kısa madde, en fazla ~30 harf], anlatan=(lambda t:govde,w,h,renk,fy,o), dinleyen=(...), renk=duvar))`
ver: hikâye 1,2 kat yavaşlar, iris geçişi olur, karakterler tahtada üç pratik ipucu yazar. `ipucu` verilince `kapak_ms` = hikâye anı x 1200. Maddeler doğru, kısa ve uygulanabilir olsun.

### SATIŞ ODAKLI (28 Aralık 2026)
Film satış için yapılır: hikâye müşterinin sorununu komik biçimde gösterir, tahta sahnesi (`ipucu`) BAM'ın bunun için SATTIĞI üç ürün/hizmeti yazar (ör. başlık "Lisansınızı / biz yenileyelim."), kapanışta "Teklif için arayın" düğmesi ve telefon çıkar (motor.CTA). Bayram filminde `import motor;motor.CTA=None`.
