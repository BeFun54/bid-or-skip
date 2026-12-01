# bid-or-skip

**Teklif ver ya da geç.**

Freelance ilanlarına bakıp *"buna teklif vermeli miyim?"* sorusunu 30 saniyede cevaplayan,
verilecekse fiyatı **senin kendi paket tablondan** türeten ve platformun karakter sınırına
sığan bir teklif yazan agent skill'i.

---

## Sorun

Freelancer'ların en pahalı hatası kötü teklif yazmak değil, **kötü işe evet demek.**

- 1.500 TL'ye beş platformlu otomasyon isteyen ilan → 3 hafta, 0 TL
- 100 TL'ye "CAPTCHA sorununu çöz" diyen ilan → hukuki risk, 0 TL
- 99.000 TL bütçeli işe 2.000 TL teklif vermek → ilk turda elenmek

Bunların hepsi aynı hatanın türevi: **ilanı okumadan fiyat vermek.**

## Ne yapar

| Adım | Çıktı |
|---|---|
| 1. İlanı ayrıştırır | Bütçe, süre, kapsam, gizli işler |
| 2. Uygunluk skoru | **TEKLİF VER / VERME / SORU SOR** + 3 maddelik gerekçe |
| 3. Fiyat türetir | Senin paket tablondan, bütçenden değil |
| 4. Kapsamı şekillendirir | Kapsam dışı listesi + faz bölümü |
| 5. Teklifi yazar | Karakter sınırına sığar, AI-slop içermez |
| 6. Kendini denetler | "Bu teklifte hangi söz tutulamaz?" |

## Gerçek vakadan

**Gelen ilan:** "Yapay zekâ destekli sosyal medya paneli — 5 platform, zamanlayıcı, AI metin,
çeviri, raporlama. Bütçe: 1.500 TL. Süre: 1 hafta. Bütçe dışı teklif kabul edilmez."

**Skill'in cevabı:**

```
KARAR: VERME
GEREKÇE:
• 5 platform entegrasyonu + panel = 280-400 saat. 1.500 TL → ~5 TL/saat.
• Facebook Grupları API'si Meta tarafından kaldırıldı; "otomatik paylaşım" resmi yoldan mümkün değil.
• Aylık işletme maliyeti (AI + hosting) tek başına bütçeden büyük.
RİSK: Sipariş açılırsa 3 hafta sonra "çalışmıyor" tartışması + kötü yorum.
```

**Karşı örnek — aynı kullanıcı, farklı ilan:**

```
Gelen ilan: "Dijital dergi pazaryeri MVP. Bütçe 99.000 TL, 1-3 ay."
İlk verilen teklif: 2.000 TL  →  ilk turda elenme sebebi
Skill'in hesabı: 3 panel + ödeme + abonelik + komisyon ≈ 180 saat
Doğru teklif: 62.000 TL / 70 gün, 4 fazlı ödeme planı
```

## Kurulum

```bash
git clone https://github.com/<kullanici>/bid-or-skip.git
```

`skills/bid-or-skip/` klasörünü ajanının skill dizinine kopyala
(OpenCode: `~/.config/opencode/skills/` veya proje içinde `.opencode/skills/`;
Claude Code: `.claude/skills/`).

Sonra profilini oluştur:

```bash
mkdir -p profile
cp skills/bid-or-skip/assets/profile.example.yaml profile/profile.yaml
```

`profile.yaml` senin **paket tablon, saat ücretin, portfolyon ve "asla" kuralların.**
Skill bu dosya olmadan çalışmaz — olmadan herkese aynı şeyi söyler, ki o zaman değeri sıfırdır.

### Profilini 5 dakikada oluştur (ekran görüntüsünden)

Paketlerini elle yazmana gerek yok:

1. İlanlarının paket ekran görüntülerini `profile/` klasörüne at
2. Ajana şunu de: *"profile klasöründeki görsellerden profilimi oluştur"*
3. Skill görselleri okur, özet tablo çıkarır, **onayını ister**
4. Onaylayınca `profile.yaml`'a `dogrulandi: true` yazılır

Bir kez okunur, YAML'a dondurulur. Sonraki oturumlarda görsel değil YAML okunur —
böylece fiyat hiçbir zaman sapmaz.

Onaysız profille (`dogrulandi: true` yoksa) skill **fiyat üretmez.**

## Betikler

Modelin aritmetik yapmasına gerek yok; hesabı betikler yapar.

```bash
# Fiyat: paketleri topla, indirim uygula, bütçe oranını gör
python skills/bid-or-skip/scripts/price.py \
  --kalem "Web Pro:2000" --kalem "Yönetim paneli:3500" --kalem "Performans:1500" \
  --butce 10000 --indirim 7

# Profil doğrulama (onay + zorunlu alanlar + sayı kontrolü)
python skills/bid-or-skip/scripts/profile_check.py profile/profile.yaml

# Teklif metni: karakter sayısı + AI klişesi + "garanti" taraması
python skills/bid-or-skip/scripts/check_chars.py teklif.txt --limit 600
```

`price.py` örnek çıktı:

```
  Web Pro                                     2.000 ₺
  Yönetim paneli                              3.500 ₺
  Performans+SEO                              1.500 ₺
--------------------------------------------------------
  Ara toplam                                  7.000 ₺
  İndirim %7.0                                 -490 ₺
  TOPLAM                                      6.510 ₺
  Yuvarlanmış öneri                           6.500 ₺

  Bütçe oranı    : %65.1
  KARAR          : TEKLİF VER
```

## Kullanım

Ajana ilanı yapıştır:

> "Şu ilana teklif vermeli miyim? *[ilan metni]*"

Skill şu formatta cevap verir:

```
KARAR      : TEKLİF VER / VERME / SORU SOR
GEREKÇE    : 3 madde
FİYAT      : 6.500 TL / 21 gün  (Web Pro 2.000 + panel 3.500 + performans 1.500)
KAPSAM DIŞI: ödeme entegrasyonu, mağaza yayını, çoklu dil
TEKLİF     : [karakter sayısı: 551 / limit: 600]
SOHBET     : [kısa takip mesajı]
RİSK       : tutulamayacak söz var mı
```

## Neyi yapmaz

- **Teklifi göndermez.** Taslak üretir; gönderme kararı ve tıklama insanda.
- **Platform kazımaz.** İlanı sen yapıştırırsın.
- **CAPTCHA aşmaz, erişim engeli delmez.** Bu tür işler kural olarak reddedilir.
- **Referans uydurmaz.** Profilinde olmayan bir müşteri adı yazmaz.

## Neden farklı

Piyasadaki teklif araçları *yazma* katmanında çalışır: daha güzel cümle, daha çok kelime.
Bu skill *karar* katmanında çalışır: bu iş alınmalı mı, kaça, hangi kapsamda.

---

## English

**bid-or-skip** is an agent skill for freelancers. Paste a job listing; it returns a
go / no-go verdict with reasoning, derives the price from *your own package table*
(not the client's budget), shapes a defensible scope, and drafts a proposal that fits
the platform's character limit — without AI-slop.

It is deliberately a **decision tool**, not a proposal generator. The most expensive
mistake in freelancing is not a badly written bid, it is accepting a bad job.

YAML profile required. No scraping, no auto-submit, no captcha bypass.

## Lisans

MIT
