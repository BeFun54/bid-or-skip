# Fiyat Türetme

Temel kural: **fiyat, alıcının bütçesinden değil, senin paket tablondan çıkar.**

Bütçe bir tavandır. Teklifi bütçeye göre yazmak, işin değerini alıcının cebine göre
belirlemek demektir. Bu, hem kısa vadede para kaybettirir hem de uzun vadede
"fiyatı pazarlık konusu olan satıcı" imajı yaratır.

---

## 1. Profil yapısı

```yaml
para_birimi: TRY
saat_ucreti: 500

paketler:
  - ilan: "Web Sitesi"
    anahtar_kelimeler: [site, web, kurumsal, landing]
    paketler:
      - ad: "Temel"
        fiyat: 500
        gun: 2
        kapsam: "Tek sayfa tanıtım"
        revizyon: 1
      - ad: "Pro"
        fiyat: 2000
        gun: 6
        kapsam: "7 sayfa, özel tasarım, veri paneli"
        revizyon: 5
        hizlandirma: { gun: 4, ek: 500 }
```

Zorunlu alanlar: `fiyat`, `gun`, `kapsam`, `revizyon`.
Varsa: `hizlandirma`, `dahil`, `haric`.

---

## 2. Eşleme

1. İlanın **ana işini** bul (tek cümleyle: "bu iş ne teslim ediyor?")
2. Profildeki `anahtar_kelimeler` ile eşleştir
3. Aynı anda birden fazla paket eşleşebilir — bu normaldir

| İlanın işi | Denk geldiği paket |
|---|---|
| 5-7 sayfa kurumsal site | Web → Pro |
| 8+ ekran, giriş, bildirim | Mobil → Pro |
| Tek kaynaktan veri çekme | Otomasyon → Temel |
| 3 panel, ödeme, komisyon | Mobil Pro + Web Pro (birleşik) |

**Eşleşme yoksa** (profilde o tür bir paket yok):
`saat_ucreti × tahmini_saat` ile ilerle ve bunu kullanıcıya söyle.

---

## 3. Ek kalemler

Pakete girmeyen ama işin kaçınılmaz parçası olan her şey ayrı kalemdir.

| Ek kalem | Ne zaman |
|---|---|
| Yönetim paneli | Paket açıklamasında panel yoksa |
| Ödeme entegrasyonu | Kart/abonelik/komisyon geçiyorsa |
| Scraper | "API ile çekme" deniyorsa (API yoksa) |
| Çoklu dil | 2+ dil isteniyorsa |
| Mağaza yayını | App Store / Play Store geçiyorsa |
| Bakım | Teslim sonrası süreklilik isteniyorsa |

**Kural:** paket açıklamasında olmayan bir şeyi "dahil" sayma. Alıcı "ilanınızda X yazıyor"
dediğinde cevabın hazır olmalı: *"O paket Y kapsıyor, sizin istediğiniz X ayrı kalem."*

---

## 4. Birleştirme

İş iki veya daha fazla pakete denk geliyorsa:

```
toplam = paket_A + paket_B + ...
teklif = toplam × 0.85–0.90
```

İndirimi **gerekçelendir**: ortak altyapı, tek müşteri, tek teslim.
İndirimi sessizce yapma — "ayrı ayrı 9.000, birlikte 8.100" diye yaz.

---

## 5. Hız

Alıcı gerçekçi olandan kısa süre istiyorsa **paket fiyatını düşürme, hız ekle**.
Profilde `hizlandirma` tanımlıysa onu kullan; yoksa:

```
ek = (normal_gun - istenen_gun) × gunluk_hizlandirma_ucreti
```

Hız eklentisi pazarlık payı değildir. Alıcı "çok para" derse cevap:
*"Hızlandırma olmadan normal süre X gün, fiyat Y."*

---

## 6. Bütçe kontrolü

```
teklif / bütçe oranı:
  < 0.30        → teklif çok düşük; kapsamı büyüt veya fiyatı yükselt
  0.60 – 1.00   → doğru bölge
  > 1.10        → bütçe yetmiyor; kapsamı küçült veya teklif verme
```

**Bütçenin tamamını yazmak** (11.111 bütçeye 11.111 teklif) sadece bütçe gerçekten
işin karşılığıysa doğrudur. Aksi hâlde "bütçemi buldu, üstüne yattı" etkisi yapar.

---

## 7. Yuvarlama

- 3 haneli: 50'nin katı (750, 1.800, 3.500)
- 4 haneli: 500'ün katı (6.500, 7.500, 9.500)
- 5+ haneli: 1.000'in katı (62.000, 118.000)

Sebep: yuvarlak olmayan rakam (6.487) "hesaplanmış" değil "uydurulmuş" görünür.

---

## 8. İşlenmiş örnek

**İlan:** 7 sayfalık kurumsal site + yönetim paneli + SEO. Bütçe 10.000 TL, 1 ay.
**Profil:** Web Pro = 2.000 / 6 gün. Panel pakette yok. Saat ücreti 500.

```
Web Pro (7 sayfa)                2.000
Yönetim paneli (ayrı kalem)      3.500
Performans + SEO + yayın         1.500
--------------------------------------
Toplam                           7.000
Birleşik (%7)                    6.500
```

Kontrol: 6.500 / 10.000 = **0.65** → doğru bölge. ✅

**İlan:** Aynı kullanıcı, 5 platformlu sosyal medya paneli. Bütçe 1.500 TL, 1 hafta.

```
Tahmini süre: 280–400 saat
Profildeki en yakın paket: Otomasyon Pro (3.500 / 10 gün) — ama kapsam 10 katı
Gerekli fiyat: ~120.000 TL
1.500 / 120.000 = 0.0125  →  VERME
```

Kontrol: oran 0.30'un çok altında → teklif verilmez. ✅
