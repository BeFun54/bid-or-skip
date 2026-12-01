# Profil Oluşturma — ekran görüntüsünden

Amaç: kullanıcının 12 paket satırını elle yazma sürtünmesini kaldırmak.
Freelancer'ın elinde zaten ilanlarının ekran görüntüsü var.

**Tek kural:** görseller **bir kez** okunur, `profile.yaml`'a dondurulur ve onaylanır.
Onaydan sonra bir daha görsel okunmaz.

---

## 1. Klasör kuralı

Kullanıcıya şunu söyle:

```
bid-or-skip/
└─ profile/
   ├─ 01-mobil-uygulama.png
   ├─ 02-web-sitesi.png
   ├─ 03-otomasyon-bot.png
   ├─ 04-masaustu.png
   └─ profile.yaml          ← burada oluşacak
```

Dosya adı serbest, ama **her ilan bir görsel** olsun. Birden fazla paket tek görselde
olabilir (Bionluk'ta üç paket yan yana gelir) — bu normaldir.

Görsel yoksa: kullanıcı paketleri elle yazar, `assets/profile.example.yaml` iskeletini doldurur.

---

## 2. Akış

```
1. profile/ klasörünü listele
2. Her görseli oku
3. Her görselden paketleri çıkar
4. profile/profile.yaml taslağını yaz
5. Kullanıcıya ÖZET TABLO göster  ← zorunlu
6. Onay al
7. Onaylanınca dogrulandi: true + kaynak + tarih yaz
```

Adım 5 atlanamaz. Adım 6 olmadan `dogrulandi` yazılmaz.

---

## 3. Görselden ne çıkarılır

Her paket için:

| Alan | Örnek | Not |
|---|---|---|
| İlan adı | "Mobil Uygulama" | Görselin başlığından |
| Paket adı | Temel / Standart / Pro | Üç sütun genelde |
| Fiyat | 7000 | **Rakamı iki kez kontrol et** |
| Süre (gün) | 10 | "10 gün" |
| Hızlandırma | 6 gün / +1800 | Varsa |
| Kapsam | tek cümle | Uzun açıklamayı sıkıştır |
| Revizyon | 7 | |
| Dahil olanlar | kaynak kodu, yayınlama… | ✓ işaretleri |
| Hariç olanlar | panel, ödeme… | – işaretleri |

**Rakam güvenliği:** fiyatı okurken `1.500` / `1500` / `1,500` karışabilir.
Türkçe biçimde nokta binlik ayırıcıdır: `7.000` = yedi bin.
Emin değilsen **sorma, tahmin etme** — kullanıcıya "şu satırdaki rakamı doğrular mısınız" de.

---

## 4. Onay tablosu (kullanıcıya gösterilecek)

```
İLAN               PAKET       FİYAT     SÜRE   REVİZYON
Mobil Uygulama     Temel       1.500 ₺   3 gün  2
Mobil Uygulama     Standart    3.500 ₺   6 gün  4
Mobil Uygulama     Pro         7.000 ₺   10 gün 7
Web Sitesi         Temel       500 ₺     2 gün  1
...
----------------------------------------------------
Toplam 4 ilan, 12 paket. Doğru mu? (e/h)
```

Kullanıcı "e" derse `dogrulandi: true` yazılır.

---

## 5. YAML iskeleti

```yaml
satici: "..."
para_birimi: TRY
dogrulandi: true
kaynak: "ekran goruntusu"
tarih: "2026-12-01"

saat_ucreti: 500
butce_orani: [0.6, 1.0]
minimum_butce: 500

asla:
  - "captcha"
  - "coklu hesap"

paketler:
  - ilan: "Mobil Uygulama"
    anahtar_kelimeler: [mobil, uygulama, ios, android]
    paketler:
      - ad: "Pro"
        fiyat: 7000
        gun: 10
        kapsam: "8-15 ekran, giris, bildirim, kaynak kod"
        revizyon: 7
        hizlandirma: { gun: 6, ek: 1800 }
        haric: ["magaza yayini", "odeme"]
```

---

## 6. Yasaklar

1. **Onaysız profil kullanılmaz.** `dogrulandi: true` yoksa fiyat üretilmez.
2. **Görsel her oturumda yeniden okunmaz.** YAML varsa YAML okunur.
3. **Okunamayan rakam tahmin edilmez.** Sorulur.
4. **Kullanıcının gerçek fiyatları public repo'ya girmez.** `profile/` klasörü
   `.gitignore` içindedir; örnek dosya ayrıdır.

---

## 7. Profil güncellenince

Yeni ilan eklendiğinde veya fiyat değiştiğinde:
- Kullanıcı yeni görseli `profile/` içine atar
- Sadece **o görsel** okunur, ilgili blok güncellenir
- `tarih` alanı yenilenir
- Diğer bloklara dokunulmaz

Tüm dosyayı baştan üretmek, onaylanmış veriyi riske atar.
