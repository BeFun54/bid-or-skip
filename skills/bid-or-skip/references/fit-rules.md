# Uygunluk Kuralları

Karar üç sonuçtan biri: **TEKLİF VER**, **SORU SOR**, **VERME**.
Kural: ölümcül işaret varsa diğer her şey anlamsızdır.

---

## 1. Ölümcül işaretler (tek başına VERME)

| # | İşaret | Nasıl anlaşılır | Gerçek örnek |
|---|---|---|---|
| 1 | **Bütçe/saat < 50 TL** | Tahmini saat × 50 > bütçe | 1.500 TL'ye 5 platformlu otomasyon (≈5 TL/saat) |
| 2 | **Kapsam/para kopuk** | Aynı işin piyasa fiyatının %10'u | 750 TL'ye ana sayfa + SEO paneli + GEO |
| 3 | **Erişim engeli aşma** | CAPTCHA çözme, rate-limit atlatma, çoklu hesap | "Botta CAPTCHA çıkıyor, çöz" |
| 4 | **Bütçe "kabul edilmeyecek" vurgusu + geniş kapsam** | Büyük harf uyarı + 5+ modül | "BELİRTİLEN BÜTÇE DIŞINDAKİ TEKLİFLER KABUL EDİLMEZ" |
| 5 | **Alıcı geçmişinde bütçe düşürme** | Aynı ilanı daha düşük bütçeyle yeniden açmış | 2.500 → 1.500 |
| 6 | **Bedava ürün talep etme** | "Önce yap, beğenirsem öderim" | Demo/çalışan sistem önceden istenmesi |

> 3 numaralı işaret **para ne olursa olsun** reddedilir. Sadece mali risk değil,
> kullanıcının hesabının kapanması ve hukuki sorumluluk riski taşır.

---

## 2. Sarı bayraklar

İki veya daha fazlası varsa **SORU SOR**'a düşür.

| # | İşaret | Neden |
|---|---|---|
| 1 | Kapsam "vb." ile bitiyor | Sınırsız genişleme |
| 2 | 1 hafta + 3+ modül | Takvim gerçek dışı |
| 3 | "API ile çekilecek" (TR kamu siteleri) | API yok, scraper gerekir |
| 4 | Ödeme/emanet isteniyor, lisans yok | 6493 sayılı Kanun |
| 5 | Tekrar eden bütçe (11.111, 5.000, 10.000) | Bütçe düşünülmemiş, pazarlık payı |
| 6 | "Uygun maliyetli" + "tam otomatik" | Birbiriyle çelişen iki istek |
| 7 | Alıcı kendi ilanına cevap yazmış | Teknik, ama kararsız olabilir |
| 8 | Aynı alıcıdan kısa sürede 2+ ilan | Fikir topluyor olabilir |
| 9 | "Kesin sipariş taahhüdüm yok" | Ön araştırma, dönüşüm düşük |

---

## 3. Yeşil işaretler

Bunlar varsa teklif verme olasılığı yüksektir; teklife daha çok emek harca.

- Kapsam madde madde, ölçülebilir
- Süre gerçekçi (kapsamla uyumlu)
- Bütçe/kapsam tutarlı
- Teknik alıcı: API adı, sürüm numarası, dosya paylaşımı teklif ediyor
- Alıcı net sorular soruyor ("hangi teknoloji, kaç gün, destek şartları")
- Mevcut sistem/bot/veritabanı var → sınırlı ve tanımlı iş
- Ödeme planı isteniyor → ciddi alıcı

---

## 4. Bütçe/saat kontrolü

Tahmini saat, kapsamdan çıkarılır (profildeki paket süreleri referans alınır).

```
oran = bütçe / (tahmini_saat × profil.saat_ucreti)

oran < 0.30  → VERME   (işin 1/3'ünden azı ödeniyor)
oran < 0.60  → SORU SOR (kapsamı daralt, fazlara böl)
oran 0.60–1.00 → TEKLİF VER
oran > 1.30  → dikkat: bütçe şişkin olabilir, kapsam gizli olabilir
```

`profil.saat_ucreti` yoksa, profildeki paketlerden geri hesapla:
`en pahalı paket fiyatı / paket süresi`.

---

## 5. Alıcı tipolojisi

Alıcı davranışı, ilan metninden okunur. Bu tipler teklif stratejisini değiştirir.

| Tip | İşaret | Strateji |
|---|---|---|
| **Teknik alıcı** | API adı, sürüm, dosya veriyor | Doğrudan konuş, süsleme yok. En iyi müşteri tipi. |
| **Aracı / ajans** | "Müşterimiz için", "biz", kapsam geniş | Son müşteriyi ve bütçesini sor. Marj onun, risk senin. |
| **Fikir toplayıcı** | Kısa sürede çok ilan, düşük bütçe | Mockup/demo verme. Teklif ver, bekle. |
| **Bütçe düşüren** | Aynı ilanı daha düşük bütçeyle yeniden açmış | Fiyatı koru. İndirim istenirse kapsamı kes. |
| **Ön araştırmacı** | "Taahhüdüm yok" | Teklif ver, düşük beklenti. Uzun mesaj yazma. |
| **Kurumsal** | Şirket adı, KDV/fatura, SLA soruyor | Resmî dil, ödeme planı, destek şartları net. |

---

## 6. Karar matrisi

```
ölümcül işaret var mı?
├─ evet → VERME (gerekçeyi yaz, dur)
└─ hayır
   ├─ sarı bayrak ≥ 2 → SORU SOR (en fazla 4 net soru)
   └─ sarı bayrak ≤ 1
      ├─ bütçe oranı 0.60–1.00 → TEKLİF VER
      └─ dışında → SORU SOR veya VERME
```

---

## 7. "VERME" derken ne yazılır

Kullanıcıya:

```
VERME — 3 sebep
1) ...
2) ...
3) ...
İstersen alıcıya kısa bir "neden teklif vermiyorum" mesajı yazayım;
bazen bütçeyi yükseltip geri dönüyorlar.
```

Alıcıya mesaj yazılacaksa: suçlama yok, teknik gerekçe var, kapı açık kalır.
Bu mesaj teklif değildir, **danışmanlıktır** ve prestij kazandırır.
