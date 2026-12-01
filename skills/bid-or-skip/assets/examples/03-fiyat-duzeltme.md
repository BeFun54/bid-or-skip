# Örnek 3 — Fiyat düzeltme — 2.000 TL'lik teklif → 62.000 TL

Bu örnek, **karar doğru ama fiyat yanlış** durumunu gösterir.

## İlan

> Dijital Dergi ve E-Gazete Pazar Yeri için MVP. Yayıncıların e-dergi, e-bülten, e-kitap ve
> podcast içeriklerini yükleyip kendi fiyatından sattığı bir pazar yeri. Satış ve aboneliklerden
> yayıncılara %20-30 komisyon. İleride çoklu para birimi.
> Projeyi büyük ölçüde yapay zekâ araçlarıyla geliştirmeyi planlıyoruz; kıdemli mühendis aramıyoruz.
>
> **Bütçe:** 99.000 TL · **Süre:** 1-3 ay · **Teklif:** 174

## Ayrıştırma

| Alan | Değer |
|---|---|
| Modüller | Okuyucu paneli, yayıncı paneli, yönetici paneli, ödeme, abonelik, komisyon, çoklu para birimi |
| Bütçe | 99.000 TL |
| Süre | 1-3 ay (gerçekçi) |
| Alıcı dili | Teknik, net, kapsam maddeli |
| Özel not | "Yapay zekâ ile geliştireceğiz, ucuz arıyoruz" |

## Karar: TEKLİF VER ✅

Kırmızı bayrak yok. Kapsam net, süre gerçekçi, bütçe tutarlı, alıcı teknik.

## Hata: verilen teklif 2.000 TL

```
2.000 / 99.000 = %2
```

Alıcının gözünde üç okumadan biri:
1. "İlanı okumamış"
2. "Hazır script kurup geçecek"
3. "Ciddi değil"

Üçü de aynı sonuç: **ilk turda elenme.**

## Doğru hesap

```
Okuyucu + mağaza + podcast     ~45 saat
Yayıncı paneli (yükleme, fiyat, rapor) ~40 saat
Ödeme + abonelik + komisyon    ~35 saat
Yönetici paneli                ~25 saat
Çoklu para birimi              ~10 saat
Test + yayına alma             ~20 saat
------------------------------------------
Toplam                        ~175 saat
```

`175 saat × 350 TL ≈ 61.000 TL` → yuvarla **62.000 TL**.

Bütçe kontrolü: `62.000 / 99.000 = 0,63` → doğru bölge ✅

## Doğru teklif

```
KARAR      : TEKLİF VER
FİYAT      : 62.000 TL / 70 gün
HESAP      : 175 saat × 350 TL
FAZLAR     : 1) mağaza+okuyucu  2) yayıncı paneli  3) ödeme+komisyon  4) yayına alma
ÖDEME      : %30 / %30 / %30 / %10
KAPSAM DIŞI: çoklu para birimi (faz 2), mobil uygulama, mağaza yayını
```

## Teklif metni (587 karakter)

```text
62.000 TL / 70 gün. React (Next.js), PostgreSQL, Prisma; depolama S3/R2, ödeme iyzico
Pazaryeri (komisyon otomatik), PDF.js okuyucu, ses CDN.
Her aşama tek başına çalışır, yayına alınır:
1) Hafta 1-3: mağaza, okuyucu, podcast, hesap/sepet.
2) Hafta 4-6: yayıncı paneli; PDF/ses yükleme, fiyat, abonelik, satış raporu.
3) Hafta 7-9: kart ile ödeme, komisyon, yönetici paneli.
4) Hafta 10: canlıya alma, KVKK, güvenlik denetimi, devir.
Ödeme: %30 başlangıç, %30 2. aşama, %30 3. aşama, %10 devir.
Kod ve sunucu sizin adınıza. Çoklu para birimi altyapısı hazır; USD/EUR ikinci fazda açılır.
```

## Ne öğretiyor

1. **"AI ile yapacağız, ucuz arıyoruz"** cümlesi, "1.000 TL veririm" demek değildir.
   Bütçe 99.000 yazıyorsa, bütçe 99.000'dir. AI beklentisi fiyatı düşürmez, sadece
   alıcının kıdem beklentisini düşürür.
2. **Bütçenin %2'si**, fiyatın düşük olması değil, **gerçek dışı** olmasıdır. Alıcı
   "ucuz" diye değil, "anlamamış" diye eler.
3. Bu ilanda `0,63` oranı doğru cevabı veriyordu. Oran kontrolü, sezgiyi yener.
4. Teklif düzenlenemiyorsa, iptal edip doğru fiyatla yeniden gönderilir. 174 teklifin
   olduğu yerde eski teklifi kimse hatırlamaz.

## Kural

> Teklif, ilan bütçesinin **%60–100** aralığında olmalı.
> %50'nin altı "okumamış", %110'un üstü "filtrelenmiş" demektir.
