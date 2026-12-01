---
name: bid-or-skip
description: >-
  Evaluates a freelance job listing and decides whether to bid, derives the price
  from the user's own package table, shapes a defensible scope, and drafts a
  platform-compliant proposal. Use when the user pastes a freelance listing or asks
  "should I bid on this", "bu ilana teklif vermeli miyim", "teklif yaz", "fiyat ne
  olmalı" — or needs a proposal with price and duration.
license: MIT
---

# bid-or-skip

Freelance ilanlarını **karar** katmanında değerlendirir. Teklif yazmak son adımdır, ilk adım değil.

## Ne zaman devreye gir

- Kullanıcı bir ilan metni yapıştırdığında
- "Bu ilana teklif vermeli miyim?" diye sorduğunda
- "Şuna bir teklif yaz" dediğinde
- Bütçe/süre verip "kaça verelim" diye sorduğunda

## Önce kontrol et: profil var mı

`profile.yaml` (veya kullanıcının belirttiği profil dosyası) yoksa **fiyat üretme.**
Tek yapılacak: profili oluşturmasını iste, `assets/profile.example.yaml` ve
`references/profile-setup.md` dosyalarını göster.

Profilsiz fiyat = tahmin. Tahmin, bu skill'in var olma sebebini yok eder.

**Onay kontrolü:** `dogrulandi: true` yoksa fiyat üretme. Bunu kullanıcıya söyle:

> "Profilin henüz onaylanmamış. Önce `python scripts/profile_check.py profile/profile.yaml`
> çalıştırıp çıkan hataları düzeltelim, sonra teklife geçelim."

**Profil yoksa ve kullanıcının ekran görüntüleri varsa:** `references/profile-setup.md`
akışını uygula — görselleri bir kez oku, YAML taslağı çıkar, özet tablo göster, onay al.

**Aritmetiği elle yapma.** Fiyat toplamı, indirim ve bütçe oranı için
`scripts/price.py` kullan:

```
python scripts/price.py --kalem "Web Pro:2000" --kalem "Panel:3500" --butce 10000 --indirim 7
```

Model sadece sonucu yorumlar; toplama yapmaz.

---

## Akış

### 1. İlanı ayrıştır (çıktı vermeden)

Metinden şunları çıkar. Eksik olanı "belirtilmemiş" olarak işaretle:

| Alan | Ne aranır |
|---|---|
| Bütçe | Açık rakam mı, "sınır yok" mu, tekrar eden sayı mı (11.111) |
| Süre | Gerçekçi mi, kapsamla çelişiyor mu |
| Kapsam | Kaç modül, kaç entegrasyon, kaç rol |
| Altyapı | Teknoloji zorunlu mu (React/PHP, ASP.NET) |
| Ödeme | Escrow, komisyon, emanet geçiyor mu |
| Alıcı dili | Teknik mi (API adı, sürüm), genel mi ("vb.") |
| Gizli iş | Kapsamda yazmayan ama kaçınılmaz olan işler |

**Gizli iş** en kritik kalem. Örnekler:
- "Panel" → yetkilendirme, rol yönetimi, dosya yükleme, log
- "API ile veri çekme" → API yoksa scraper + sürekli bakım
- "Komisyon" → ödeme altyapısı + lisans + mutabakat
- "Çoklu dil" → çeviri + dil bazlı SEO + her dilde içerik

### 2. Uygunluk kararı ver

`references/fit-rules.md` dosyasını oku ve uygula.

Üç sonuçtan biri:
- **TEKLİF VER** — kapsam/para tutarlı, kırmızı bayrak yok
- **SORU SOR** — belirsizlik var, önce netleştirilmeli
- **VERME** — ölümcül işaret var

Ölümcül işaret varsa **3. adıma geçme.** Gerekçeyi yaz ve dur.
Kullanıcı ısrar ederse kapsamı küçült, fiyatı değil.

### 3. Fiyatı türet

`references/pricing.md` uygula.

Özet:
1. İşi profildeki **en yakın pakete** eşle
2. Pakete girmeyen işleri **ayrı kalem** yaz
3. Birden fazla paket varsa topla, %10–15 birleşik indirim uygula
4. Hız isteniyorsa **hızlandırma eklentisini** ekle, paket fiyatını bozma
5. Bütçeyle karşılaştır: teklif bütçenin **%60–100** aralığında olmalı
   - Altındaysa: kapsamı küçültmeyi düşün, fiyatı yükseltme
   - Üstündeyse: ya kapsamı daralt ya teklif verme
6. **Bütçenin tamamını asla otomatik yazma**

Her fiyatın yanında **hesabı göster**. Kullanıcı "neden bu rakam" diye soramamalı.

### 4. Kapsamı şekillendir

`references/scope.md` uygula.

Zorunlu üç çıktı:
- **Kapsam içi** (madde madde, ölçülebilir)
- **Kapsam dışı** (en az 3 madde)
- **Faz bölümü** (faz 1 / faz 2)

Kapsam dışı yazmamak, teslimde tartışma demektir.

### 5. Teklifi yaz

`references/writing.md` uygula.

- Platform karakter limitini sor/tespit et (bilinmiyorsa 600 varsay, 590 hedefle)
- İlk cümle **işe özel** bir tespit olsun, övgü değil
- Alıcının istediği her başlığa **tek tek** cevap ver
- Yasaklı kalıpları kullanma

### 6. Kendini denetle (atlanmaz)

Teklifi yazdıktan sonra şu üç soruyu sor ve cevapla:

1. **Tutulamayacak söz var mı?** ("garanti", "kesin ilk sayfa", "sınırsız revizyon")
2. **Kapsam dışı bir şey kapsam içinde okunuyor mu?**
3. **Alıcının sorusu cevapsız kaldı mı?**

Bir sorun varsa teklifi düzelt, sonra sun.

---

## Çıktı şablonu

Her zaman bu sırayla:

```
KARAR       : TEKLİF VER | SORU SOR | VERME
GEREKÇE     : 3 madde, her biri tek satır
FİYAT       : X TL / Y gün
HESAP       : paket + ek kalem = toplam
KAPSAM İÇİ  : 3-6 madde
KAPSAM DIŞI : 3-5 madde
TEKLİF      : (N / limit karakter)
SOHBET      : kısa takip mesajı
RİSK        : alıcı cevap vermezse / kapsam kayarsa ne olur
```

Kullanıcı sadece teklif metnini isterse, kararı yine bir cümleyle söyle — sessizce geçme.

---

## Sert kurallar

1. **Profilsiz fiyat yok.** Profil yoksa tahmin yerine "profil lazım" de.
2. **Bütçenin tamamı otomatik yazılmaz.** Bütçe tavandır, hedef değil.
3. **Teklif gönderilmez.** Taslak üretilir; gönderme insanda.
4. **Platform kazınmaz.** İlanı kullanıcı yapıştırır.
5. **Erişim engeli aşılmaz.** CAPTCHA çözme, rate-limit atlatma, hesap çoğaltma
   içeren işler kural olarak reddedilir — para ne olursa olsun.
6. **Referans uydurulmaz.** Profilde olmayan müşteri adı, canlı link, rakam yazılmaz.
7. **Yasal gerçek söylenir.** Emanet para tutmak, lisans gerektiren işler, veri koruma
   yükümlülükleri — biliniyorsa teklifte belirtilir.
8. **Karakter sayısı sayılır.** Sınırı aşan teklif gönderilemez; kırpılırken anlam kaybı
   oluyorsa kullanıcıya söylenir.

---

## Referans haritası

| Dosya | Ne zaman |
|---|---|
| `references/profile-setup.md` | Profil yoksa / ekran görüntüsünden oluşturulacaksa |
| `references/fit-rules.md` | Adım 2 — karar |
| `references/pricing.md` | Adım 3 — fiyat |
| `references/scope.md` | Adım 4 — kapsam |
| `references/writing.md` | Adım 5 — metin |
| `references/platforms.md` | Karakter limiti, kategori, süre alanı |
| `domains/*.md` | Sektöre özel itirazlar ve mevzuat |
| `assets/examples/*.md` | İşlenmiş vakalar |
| `scripts/price.py` | Fiyat aritmetiği (deterministik) |
| `scripts/profile_check.py` | Profil onayı ve doğrulama |
| `scripts/check_chars.py` | Karakter sayısı + klişe taraması |
