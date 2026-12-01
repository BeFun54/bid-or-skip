# Platform Notları

Platforma özel kurallar teklifin şeklini değiştirir. **Kesin olmayan her bilgi
"doğrula" notuyla yazılmalı** — platformlar arayüz ve limit değiştirir.

> Bu dosyadaki rakamlar 2026 başı itibarıyla bilinen davranışlardır.
> Teklif göndermeden önce platformun kendi ekranındaki limiti kontrol et.

---

## Bionluk (TR)

| Konu | Davranış | Teklif üzerindeki etkisi |
|---|---|---|
| Teklif açıklaması | **~600 karakter** | Hedef 590; kapsam dışı asla kırpılmaz |
| Teklif düzenleme | Düzenlenemez; iptal + yeniden gönderim | Göndermeden önce iki kez kontrol |
| Teklif hakkı | Sınırlı (kredi/limit) | Her ilana teklif verilmez — filtre şart |
| Kategori | Sipariş ve ihtilafta **delil** | Teslim edilen şey kategoriyle uyumlu olmalı |
| Sohbet | Alıcı yazana kadar açılmaz (genelde) | Teklif metni tek başına ayakta durmalı |
| "Mesaj At" | Teklifsiz mesaj gönderilebilir | Reddetme/danışmanlık mesajı için kullan |
| Puanlama | Sipariş iptali puanı etkiler | Yanlış fiyatla sipariş açmak, iptalden kötüdür |
| Kategori uyumu | "Mobil uygulama" siparişine web teslim etmek ihtilaf riski | Teslim ile kategori aynı olmalı |

**Kritik:** Bionluk'ta teklif tutarı bağlayıcıdır. Sohbette başka fiyat konuşmak
sipariş tutarını değiştirmez.

---

## Upwork (global)

| Konu | Davranış | Etkisi |
|---|---|---|
| Bağlantı kredisi | Her teklif **Connects** harcar (ücretli) | Teklif maliyeti var → filtre daha da önemli |
| Cover letter | Görece uzun, ~5.000 karakter | 600 sınırı derdi yok, ama ilk 2 satır belirleyici |
| Escrow | Milestone bazlı | Ödeme planı teklifte yazılmalı |
| Profil | Portfolyo ve JSS görünür | Teklifte referans vermek normal |
| Sorgu/teklif | Kategori ve saatlik/sabit ücret seçimi | Sabit ücret + milestone önerilir |

**Strateji:** Connects maliyeti yüzünden "her ilana teklif" yaklaşımı zarar ettirir.
`fit-rules.md` burada daha katı uygulanır.

---

## Fiverr / benzeri (paket bazlı)

- Satıcı **paket** satar; alıcı brief bırakır.
- Teklif değil, **paket + özel teklif** mantığı geçerlidir.
- Kapsam paket tanımına bağlıdır → `pricing.md` doğrudan uygulanır.
- Paket açıklaması, teslimde sözleşmedir. "Dahil" yazmadığın şey dahil değildir.

---

## Freelancer.com / diğerleri

- Genelde bid + milestone yapısı.
- Teklif metni karakter sınırı platforma göre değişir (genelde 1.500–3.000).
- "Guaranteed" / "sponsorlu" teklif seçenekleri ücretlidir.

---

## Ortak kurallar (her platform)

1. **Platform dışına taşınma.** WhatsApp/telefon istemek kural ihlali olabilir ve
   ihtilafta kanıtı yok eder.
2. **Kategori = sözleşme.** Teslim edilen şey, açılan kategorinin kapsamında olmalı.
3. **Sohbet ≠ sipariş.** Fiyat ve kapsam, sipariş açıklamasına da yazılmalı.
4. **Sipariş açıklaması** her zaman teklif metninden daha ayrıntılı olmalı.
5. **Otomatik gönderim yok.** Skill taslak üretir; gönderme insan işidir.

---

## Karakter sınırı bilinmiyorsa

```
varsayılan_sinir = 600
hedef = 590
```

Sebep: en kısıtlayıcı yaygın platform 600 kullanıyor. Daha uzun sınıra sahip
platformlarda 590 karakterlik teklif zaten yeterli ve daha okunur.
