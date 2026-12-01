# Sektör Kartı: E-Ticaret ve Pazaryeri

Bu kart, pazar yeri / komisyon / ödeme geçen ilanlarda teklifi **uzman** seviyesine çıkarır.

---

## 1. Emanet para = lisans

**En kritik bilgi.** Türkiye'de müşterinin parasını havuzda tutup sonra satıcıya aktarmak
6493 sayılı Kanun kapsamında **ödeme hizmeti** sayılır ve lisans gerektirir.

- Platform kendi emanet hesabını **tutamaz**
- Çözüm: lisanslı bir ödeme kuruluşunun **pazaryeri / alt üye işyeri** modeli
  (iyzico Pazaryeri, PayTR vb.)
- Satıcılar/ustalar "alt üye işyeri" olarak eklenir, komisyon otomatik kesilir
- Armut ve benzeri platformlar da fiilen böyle çalışır

**Teklifte kullan:**
> "Emanet para tutmak 6493 sayılı Kanun kapsamında ödeme hizmetidir ve lisans gerektirir.
> Platform kendi emanetini tutamaz; iyzico Pazaryeri üzerinden alt üye işyeri modeliyle kurulur."

Bu tek cümle, 30 teklifin 29'unda olmayacak.

---

## 2. Komisyon mimarisi

Komisyon "yüzde alan bir alan" değildir. Dört soru vardır:

| Soru | Neden önemli |
|---|---|
| Kimden? | Ustadan/satıcıdan almak standart; alıcıdan almak fiyatı şişirir |
| Ne zaman doğar? | Teklif kabulünde mi, iş bitiminde mi |
| Nasıl tahsil edilir? | Kart üzerinden mi, hakedişten mi |
| İade/iptalde ne olur? | Komisyon geri alınır mı |

Faz 1'de önerilen güvenli model: **komisyon hesaplanır ve kayda geçer, para çekilmez.**

---

## 3. Zorunlu yasal kalemler

| Konu | Ne gerekir |
|---|---|
| KVKK | Aydınlatma metni, çerez politikası, veri işleme envanteri |
| ETBİS | Aracı hizmet sağlayıcı kaydı (e-ticaret mevzuatı) |
| Mesafeli satış | Cayma hakkı, iade prosedürü |
| Fatura | Komisyon için e-fatura, satıcıya hakediş mutabakatı |

Teklifte bunları "2. faz / hukuki süreç" olarak ayır; ilk sürüme sıkıştırma.

---

## 4. İki taraflı pazarın gerçek problemi

Yazılım değil, **arz-talep dengesi**. Teklife şunu koy:

> "Bu tür platformlarda asıl risk yazılım değil, ilk satıcı ve ilk alıcıyı getirmek.
> Tek şehir + tek dikeyle başlamanızı öneririm."

Bu cümle, alıcıya "sen sadece kod istemiyorsun, iş kuruyorsun" mesajı verir.

---

## 5. Teknik tuzaklar

- **Çoklu para birimi**: kur farkı + vergi + muhasebe. Faz 2'ye at.
- **Kargo entegrasyonu**: her kargo firması ayrı API, ayrı sözleşme.
- **Stok senkronizasyonu**: pazaryerleri arası gerçek zamanlı stok = ayrı proje.
- **İade süreci**: en çok atlanan ve en çok tartışma çıkaran modül.

---

## 6. Teklif iskeleti

```
Faz 1: katalog + sepet + sipariş + yönetim paneli (ödeme yok)
Faz 2: iyzico Pazaryeri + komisyon + hakediş + iade
Faz 3: çoklu para birimi, kargo, pazaryeri entegrasyonları
```

Teklifte faz 1'i fiyatla, faz 2-3'ü "ayrı kalem" olarak tanımla.
