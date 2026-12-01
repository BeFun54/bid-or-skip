# Sektör Kartı: Otomasyon, Bot ve Veri Çekme

Bu kart, "API ile veri çekeceğiz" diyen ilanların %90'ında teklifi kurtarır.

---

## 1. "API var" varsayımı

Alıcı "resmi API ile çekeceğiz" diyorsa, önce **API'nin gerçekten var olup olmadığını** sor.

| Kaynak | Gerçek |
|---|---|
| Türk kamu siteleri (MEB, belediye, il müdürlükleri) | Genelde **resmî API yok** → scraper |
| E-ticaret siteleri | Çoğunda yok; varsa da satıcıya kapalı |
| Sosyal platformlar | Var ama **onay/denetim** gerektirir |
| Banka/ödeme | Var, sözleşme + lisans gerekir |

**Teklifte kullan:**
> "Bu siteler resmî API yayınlamıyor; sistem sayfayı okuyarak çeker.
> Yapı değişirse güncelleme gerekir ve site erişimi kısıtlayabilir."

Bu cümle, işin gerçek maliyetini (bakım) baştan görünür kılar.

---

## 2. Scraper bakımı ayrı bir gelir kalemidir

Scraper yazmak bir kez; **çalıştırmak sürekli**. Teklife yaz:

- İlk sürümde 1 kez ücretsiz uyarlama
- Sonrası aylık bakım paketi
- Kaynak değişince haber verme yükümlülüğü kimde

Bunu yazmazsan 6 ay bedava tamirci olursun.

---

## 3. Platform API gerçekleri (kritik)

"Sosyal medya otomasyonu" isteyen ilanlarda bu tablo işi bitirir:

| Platform | Kısıt |
|---|---|
| **Facebook Grupları** | Meta Gruplar API'sini kaldırdı; üçüncü taraf uygulamayla gruba otomatik paylaşım **resmî yoldan mümkün değil** |
| **Facebook Sayfaları** | Uygulama incelemesi + işletme doğrulaması gerekir (haftalar) |
| **LinkedIn** | Kişisel hesap gönderisi olur; **şirket sayfası** için ek program onayı |
| **TikTok** | İçerik yükleme API'si denetimden geçmezse paylaşımlar yalnızca özel/private gider |
| **YouTube** | Yükleme kota tüketir (günlük varsayılan kotalarla günde ~6 video); denetlenmemiş projelerde videolar kilitli kalabilir |

**Sonuç:** Bu projelerde kritik yol kod değil, **onay sürecidir**. Ve onaylar
müşterinin kendi adına, kendi işletme doğrulamasıyla yapılır — yazılımcı hızlandıramaz.

Teklife yaz:
> "5 platformun tamamı ilk sürümde canlı olamaz; onay süreçleri müşteri adına yürür."

---

## 4. Yasal sınır

| İstenen | Durum |
|---|---|
| Kendi hesabın için otomasyon | Genelde kabul edilebilir (ToS'a bak) |
| CAPTCHA aşma, rate-limit atlatma | ❌ Reddet |
| Çoklu hesap yönetimi (anti-detect browser) | ❌ Yüksek risk |
| Rakip siteden toplu veri çekme | ⚠️ ToS ve veri koruma riski |
| Kamuya açık ilan/bildirim toplama | ✅ Genelde düşük risk |

**CAPTCHA aşma talebi geldiğinde:** sorun CAPTCHA değil, **tespit**tir.
Site botu fark ettiği için CAPTCHA'yı zorunlu kılıyordur. "Düzeltilecek bir hata" yoktur.
Bu iş reddedilir; istenirse ücretli **teşhis raporu** önerilir.

---

## 5. Doğru mimari

```
Zamanlayıcı (cron / queue)
  └─ Kaynak okuyucu (scraper veya API istemcisi)
      └─ Normalize + tekilleştirme
          └─ Veritabanı
              └─ Bildirim (e-posta / Telegram / push)
                  └─ Hata kaydı + yeniden deneme
```

Atlana üç şey: **tekilleştirme** (aynı ilan iki kez bildirilir), **yeniden deneme**
(site bir kez düşünce iş durur), **hata görünürlüğü** (sessizce ölür, kimse fark etmez).

---

## 6. Fiyatlandırma notu

Otomasyon işlerinde süre tahmini şu formülle yapılır:

```
temel (1 kaynak, 1 çıktı)          = 8–12 saat
+ her ek kaynak                    = 4–8 saat
+ arayüz (GUI)                     = 6–10 saat
+ zamanlayıcı + bildirim           = 4–6 saat
+ panel / konfigürasyon            = 8–12 saat
+ dağıtım (kurulum, servis)        = 3–5 saat
```

1 kaynak + Excel çıktı = iki günlük iş. Beş platform + panel = iki aylık iş.
Aynı ilanda "hepsi" isteniyorsa, kapsam/para oranı kontrol edilir.
