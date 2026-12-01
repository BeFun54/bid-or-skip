# Kapsam Şekillendirme

Temel kural: **bütçe yetmiyorsa fiyatı düşürme, kapsamı küçült.**

Fiyatı düşürmek kalıcı bir sinyaldir ("benim fiyatımda pay var").
Kapsamı küçültmek ise sadece o işi tanımlar.

---

## 1. Zorunlu üç blok

Her teklifte üç liste olur. Biri eksikse teslimde tartışma çıkar.

### Kapsam içi
Ölçülebilir maddeler. "Kaliteli tasarım" değil, "7 sayfa, mobil uyumlu, panelden
düzenlenebilir". Her madde teslimde kontrol edilebilir olmalı.

### Kapsam dışı
En az 3 madde. Bunlar alıcının en çok isteyeceği ama fiyata girmeyen şeylerdir:
- Ödeme/kart entegrasyonu
- Mağaza yayını (App Store / Play Store)
- Çoklu dil
- Bakım / aylık destek
- API/veri kaynağı değişikliğinde güncelleme
- İçerik yazımı, fotoğraf, logo

### Faz bölümü
Uzun veya riskli işlerde:
```
Faz 1 (bu teklif) — çalışan çekirdek
Faz 2 (ayrı kalem) — ödeme, panel, çoklu dil
```

Faz bölmek işi küçültmez; **riski** küçültür. Alıcı faz 1'i görüp devam kararı verir.

---

## 2. Bütçe düşükse ne kesilir

Kesme sırası (en güvenli → en riskli):

1. **Mağaza yayını** → APK/TestFlight ile test, mağaza 2. faz
2. **Ödeme entegrasyonu** → ekran görünür, para 2. faz
3. **Çoklu dil** → tek dil ile başla
4. **Yönetim paneli** → içerikleri sen güncelle (bu aynı zamanda bağımlılık yaratır)
5. **Analitik/raporlama** → temel metriklerle başla
6. **Entegrasyon sayısı** → 5 platform yerine 1 platform

**Kesilmeyecekler:**
- Güvenlik (yetkilendirme, doğrulama)
- Teslim edilebilirliğin kendisi (çalışan çekirdek)
- Yasal zorunluluklar (KVKK metni, çerez, aydınlatma)

---

## 3. Sınır cümlesi bankası

Teklife hazır yapıştırılabilir. Hepsi "hayır" der ama kapıyı kapatmaz.

**Revizyon:**
> "1 tur revizyon dahil. Sonraki turlar saat ücreti üzerinden."

**İçerik:**
> "Metin, fotoğraf ve video tarafı sizden; süre içerik geldiği gün başlar."

**API/veri kaynağı:**
> "Kaynak site yapısını değiştirirse güncelleme ayrı kalem; ilk sürümde 1 kez ücretsiz."

**Mağaza:**
> "App Store / Play Store yayını ikinci faz; ilk sürüm web tabanlı, telefonda uygulama gibi çalışır."

**Ödeme:**
> "Kartlı tahsilat ikinci faz. Türkiye'de emanet para tutmak lisans gerektirdiği için lisanslı altyapı (iyzico Pazaryeri) ile kurulur."

**Destek:**
> "Teslim sonrası 30 gün ücretsiz hata düzeltme. Yeni özellik ve yeni entegrasyon bu kapsamda değil."

**Kapsam genişlemesi:**
> "Kapsam dışındaki her istek ayrı teklif konusu."

---

## 4. Kapsam kayması savunması

Alıcı teslimden sonra "bir de şu olsun" derse:

1. **Önce yazılı kaynağı göster:** "Teklifte kapsam dışı olarak yazmıştım."
2. **Suçlama yok:** "İkimiz de bunu konuşmadık, şimdi ekleyelim."
3. **Bedel söyle:** küçükse "yarım gün, X TL", büyükse "ayrı faz".
4. **Bedava yapma.** İstisna: senin hatan olan bir eksik.

Bedava yapılan ilk küçük ek, sonraki tüm istekleri bedava yapar.

---

## 5. Kapsam dışı yazmanın ölçüsü

Çok uzun liste (15 madde) güvensizlik gibi durur ve alıcıyı korkutur.
3–5 madde yeterli; en çok istenecek olanları seç.

İyi bir kapsam dışı listesi, alıcının "zaten bunu sormayacaktım" dediği ama
sipariş sonrası "bir de şu" diyeceği maddelerden oluşur.

---

## 6. Süre ve kapsam ilişkisi

| Kapsam | Gerçekçi süre |
|---|---|
| Tek sayfa / tek script | 1–3 gün |
| 5-7 sayfa site | 5–10 gün |
| Panelli site | 10–20 gün |
| 8-15 ekran mobil uygulama | 10–20 gün |
| Çok rollü platform (2+ panel, ödeme) | 45–90 gün |

Süre, kapsamın **sonucudur**; alıcının isteğine göre yazılmaz.
Kısa süre istenirse hız eklentisi (bkz. `pricing.md`), kapsam kesme veya
alıcıyı reddetme — üçü de geçerli cevaptır.
