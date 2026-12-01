# Örnek 1 — VERME — "CAPTCHA sorununu çöz" (100 TL)

## İlan

> MultiLogin programı için Python ile çalışan bir masaüstü bot yaptırdım. Ancak bot otomatik
> işlemler sırasında CAPTCHA doğrulamasına takılıyor. Manuel kullanımda aynı sorun yaşanmıyor.
> Mevcut botun incelenerek sorunun tespit edilmesini ve giderilmesini istiyorum.
> Python, Selenium ve MultiLogin API konusunda deneyimli yazılımcılar iletişime geçebilir.
>
> **Bütçe:** 100 TL · **Süre:** Birkaç gün

## Ayrıştırma

| Alan | Değer |
|---|---|
| İşin özü | Bilinmeyen bir kod tabanında hata ayıklama |
| Bütçe | 100 TL |
| Süre | Birkaç gün |
| Gizli iş | Kod inceleme, ortam kurulumu, Multilogin hesabı, hedef siteye erişim, test |
| Teknik ipucu | "Manuelde sorun yok, botta var" → tespit sorunu |

## Karar: VERME

**Ölümcül işaret #1 — bütçe/saat:**

```
Tahmini süre: 8–20 saat (yabancı kod + ortam + tespit)
100 TL / 10 saat = 10 TL/saat
Eşik: 50 TL/saat  →  oran 0.20  →  VERME
```

**Ölümcül işaret #3 — erişim engeli aşma:**

CAPTCHA'yı otomatik aşmak, hedef sitenin kullanım şartlarına aykırı. Hesap kapatma
ve hukuki risk kullanıcının değil, işi yapanın üstünde kalır.

**Kapsam/para kopukluğu:**

Alıcı "Python, Selenium ve MultiLogin konusunda deneyimli" arıyor ama 100 TL veriyor.
Bu ikisi aynı cümlede olamaz — gerçekten o deneyime sahip biri bu işe bakmaz.

## Ne öğretiyor

1. **"Manuelde çalışıyor" cümlesi teşhisin kendisidir.** CAPTCHA farklı davranmıyor;
   site botu fark ediyor. Bu, "düzeltilecek hata yok" demektir.
2. Bütçe 100 TL ise, iş ne olursa olsun teklif verilmez. Profildeki en ucuz paket
   bile 500 TL — bütçe fiyat aralığının dışında.
3. Teklif vermemek, **danışmanlık mesajı** yazmaya engel değil. Aşağıdaki mesaj
   teklif değildir, prestij kazandırır.

## Bunun yerine gönderilebilecek mesaj (teklif değil)

```text
Merhaba. Teklif vermiyorum, sebebini de açık yazayım, işinize yarar.

Anlattığınız durum bir CAPTCHA hatası değil, tespit sorunu. Manuel kullanımda sorun
çıkmıyor, botta çıkıyor demeniz bunu gösteriyor: site CAPTCHA'yı farklı davranmıyor,
sizin botunuzu fark ediyor.

Multilogin ve Selenium ikilisinde en sık sızan yerler: webdriver izleri, profilin
API ile mi elle mi başlatıldığı, tıklama/yazma hızı ve eşzamanlı istek sayısı.
Bunlar tek satırlık düzeltmeler değil; her biri ayrı test ister ve hiçbiri kalıcı
garanti vermez.

Ayrıca dürüst olayım: CAPTCHA'yı otomatik aşmak hedef sitenin kullanım şartlarına
aykırı ve hesaplarınızın kapanma riski var. Bu riski bu bütçedeki bir işin içine
koymak istemem.

İsterseniz bir saatlik teşhis yapıp hangi katmanda takıldığınızı raporlayabilirim.
```

## Çıkarılan ders

> Bir ilanda "şu sorunu çöz" yazıyorsa ve sorun bir platformun **güvenlik mekanizmasıysa**,
> teklif verme. Çözüm satmak, çözülemeyecek bir söz vermektir.
