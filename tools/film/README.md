# BAM film modeli
Reels filmleri: 1080x1920, 30 fps, antrasit zemin, tek vurgu rengi (sarı), kapanışta logo.
- `motor.py` ortak çizimler (masa, monitör, laptop, telefon, kişi), yazı, kapanış, kodlama. `ses.py` telifsiz müzik.
- `f01..f03` örnek filmler. Yeni film: birini kopyala, `sahne(c,t)` yaz, `calistir(sahne, e, vurus)` çağır (kapanış e. saniyede başlar, film e+4 sn sürer).
- Önizleme: `python3 fXX.py still` (still.png). Çıktı: `python3 fXX.py /tam/yol/film.mp4`.
- Gerekli: `pip install --break-system-packages cairocffi`
- Kural: bir fikir, bir nesne, 3-4 kısa cümle. Yazı x 90-990, y 250-720 arasında; sahne y 720-1550. Yazı ve nesne üst üste gelmez.
- Yayın sırası: `reels/kuyruk.json`
- Motor yardımcıları: `orta`, `zemin`, `cizgi`, `buyu`, `kilit`, `onay`, `sunucu`, `at`, `fall`, `eo`, `io`, `back`. Olumsuz durum rengi `KR`, nötr `GR`.
