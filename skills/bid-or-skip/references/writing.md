# Yazım Kuralları

Teklifin işi: **alıcının 30 saniyede "bu adam işi anlamış" demesini sağlamak.**
Güzel cümle kurmak değil.

---

## 1. İlk cümle kuralı

İlk cümle **işe özel bir tespit** olmalı. Övgü, teşekkür, kendini tanıtma değil.

| ❌ Yanlış | ✅ Doğru |
|---|---|
| "Merhaba, projenizi inceledim ve çok heyecanlandım." | "Facebook Grupları API'si Meta tarafından kaldırıldı, o kısım resmi yoldan çalışmaz." |
| "Harika bir fikir, bayıldım." | "Bütçe 1.500 TL, kapsam 5 platform — oran tutmuyor." |
| "10 yıllık deneyimimle..." | "Komisyon modeli kurulacaksa önce para akışını netleştirmek gerek." |

Alıcı ilk cümlede **kendi işine dair bilmediği bir şey** okumalı.

---

## 2. Yasaklı kalıplar (AI-slop)

Bunlar teklifi "yapay zekâ yazmış" hissine çevirir. Kullanma.

**Açılış klişeleri**
- "Merhaba, umarım iyisinizdir"
- "Projenizi büyük bir ilgiyle inceledim"
- "Böyle bir projede yer almak benim için heyecan verici"
- "Harika bir fikir!"

**Boş övgü**
- "Vizyonunuz gerçekten etkileyici"
- "Projenin potansiyeli çok yüksek"

**Yapay bağlaçlar**
- "Sadece ... değil, aynı zamanda ..."
- "Ayrıca", "Bununla birlikte", "Dolayısıyla" — üst üste kullanıldığında
- "Bu bağlamda", "Söz konusu"

**Üçlü sıralama takıntısı**
- "hızlı, güvenilir ve ölçeklenebilir" (her şeye aynı üçlü)
- "modern, şık ve kullanıcı dostu"

**Aşırı tire**
- Cümle içinde iki-üç em-dash. Teklif metninde en fazla bir tane.

**Garanti dili**
- "kesinlikle", "garanti ederim", "ilk sayfaya çıkarırız", "%100 memnuniyet"
- SEO'da: "ilk sayfa garantisi veren biri size yalan söylüyordur" ✅
- "İlk sayfaya çıkarırız" ❌

**Kapanış klişeleri**
- "Sizinle çalışmayı dört gözle bekliyorum"
- "Her türlü sorunuz için buradayım"

---

## 3. Yapı

- **Kısa paragraf.** 2–4 satır. Uzun blok okunmaz.
- **Sayı kullan.** "Hızlı" değil "6 saniyede açılır". "Uygun fiyat" değil "6.500 TL".
- **Madde işareti ölçülü.** 3–6 madde; 12 maddelik liste kapsam değil, korku verir.
- **Somut olan kazanır.** "Modern tasarım" değil "7 sayfa, mobil uyumlu, panelden düzenlenebilir".

---

## 4. Alıcının sorularına birebir cevap

Alıcı 5 şey sorduysa 5'ine cevap ver, **aynı sırayla**.
Sıra eşleşmesi, "okudum" demenin en pahalı ve en etkili yoludur.

Örnek:
> "Teknoloji / süre / fiyat / önceki projeler / destek şartları" diye sormuşsa,
> teklifin de tam bu beş başlıkla ilerlesin.

---

## 5. Karakter sınırı

Platformda sınır varsa:

1. Sınırı sor veya `references/platforms.md`'den bak. Bilinmiyorsa **600** varsay.
2. Hedef: **sınır − 10** (satır sonu CRLF sayılırsa diye pay bırak).
3. Say: `scripts/check_chars.py` kullan.
4. Kırpma sırası: nezaket cümleleri → örnek/referans → süre detayı → **asla kapsam dışı**.

Kapsam dışı listesi kırpılmaz. Onsuz teklif, sözleşmesiz iştir.

---

## 6. Teklif metni ≠ sohbet mesajı

İki ayrı metin, iki ayrı iş.

| | Teklif metni | Sohbet mesajı |
|---|---|---|
| Amaç | Şartları sabitlemek | İnsan teması kurmak |
| İçerik | Kapsam, fiyat, süre, ödeme | Neden ben, ne fark ettim |
| Ton | Kuru, net, madde madde | Sıcak ama yalvarmayan |
| Uzunluk | Sınıra kadar | 4–8 satır |

Sohbet mesajında **fiyat tekrar edilmez** (gerekiyorsa bir kez), ve
**ısrarcı olunmaz**. Bir kez yazılır, cevap beklenir.

---

## 7. Kendini denetleme (yazdıktan sonra)

Her teklif için üç soru:

1. **Tutulamayacak söz var mı?** ("garanti", "sınırsız", "kesin")
2. **Kapsam dışı bir şey kapsam içinde okunuyor mu?**
3. **Alıcının sorusu cevapsız kaldı mı?**

Üçünün de cevabı "hayır" değilse, teklif hazır değil.

---

## 8. Uzunluk referansı

| Teklif tipi | Hedef |
|---|---|
| Kısa ilan, net kapsam | 400–550 karakter |
| Çok maddeli ilan | 550–600 karakter |
| Sohbet mesajı | 400–900 karakter |
| Teknik gerekçe (chat) | 600–1.200 karakter |

Teklif metnine "merhaba, nasılsınız" yazma. Karakter sınırı olan yerde nezaket lükstür;
onun yerine ilk cümlede değer ver.
