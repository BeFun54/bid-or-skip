#!/usr/bin/env python3
"""bid-or-skip — deterministik fiyat aritmetiği.

Model matematik yapmaz; bu betik yapar. Skill, profile.yaml'dan okuduğu
rakamları `--kalem` olarak geçirir.

Kullanım:
    python price.py --kalem "Web Pro:2000" --kalem "Panel:3500" --butce 10000
    python price.py --kalem "Mobil Pro:7000" --kalem "Scraper:750" --hiz 1800 --butce 11111
    python price.py --kalem "A:2000" --kalem "B:3000" --indirim 15 --butce 9000 --json

Argümanlar:
    --kalem  "Ad:fiyat"   (birden fazla verilebilir)
    --butce  sayı         (oran hesabı için)
    --indirim yüzde       (7 veya 0.07)
    --hiz    sayı         (hızlandırma eklentisi)
    --json                makine okunur çıktı
"""

import argparse
import json
import re
import sys

ESIKLER = [
    (0.30, "VERME", "İşin 1/3'ünden azı ödeniyor. Kapsam bu bütçeye sığmaz."),
    (0.60, "SORU SOR", "Kapsamı daralt veya fazlara böl. Fiyatı düşürme."),
    (1.00, "TEKLİF VER", "Doğru bölge."),
    (1.10, "SINIRDA", "Bütçe tam denk geliyor; kapsam kaymasına açık."),
    (99.0, "BÜTÇE YETERSİZ", "Bütçe işin altında. Kapsamı kes veya teklif verme."),
]


def sayi(metin):
    """'7.000', '7000', '7,000' gibi girişleri 7000 yapar."""
    s = str(metin).strip().replace(" ", "").replace("₺", "").replace("TL", "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    elif re.fullmatch(r"\d{1,3}(,\d{3})+", s):
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Sayı okunamadı: {metin!r}")


def yuvarla(deger):
    """Sunulabilir yuvarlak sayıya çek."""
    if deger < 1000:
        adim = 50
    elif deger < 10000:
        adim = 500
    elif deger < 100000:
        adim = 1000
    else:
        adim = 5000
    return int(round(deger / adim) * adim)


def tl(x):
    return f"{int(round(x)):,}".replace(",", ".") + " ₺"


def main():
    p = argparse.ArgumentParser(description="Teklif fiyatı hesaplayıcı")
    p.add_argument("--kalem", action="append", default=[],
                   help='"Ad:fiyat" biçiminde, birden fazla verilebilir')
    p.add_argument("--butce", type=sayi, default=None, help="Alıcının bütçesi")
    p.add_argument("--indirim", type=float, default=0, help="Yüzde (7) veya oran (0.07)")
    p.add_argument("--hiz", type=sayi, default=0, help="Hızlandırma eklentisi")
    p.add_argument("--json", action="store_true", help="Makine okunur çıktı")
    a = p.parse_args()

    kalemler = []
    for k in a.kalem:
        if ":" not in k:
            print(f"HATA: --kalem 'Ad:fiyat' biçiminde olmalı → {k!r}", file=sys.stderr)
            return 2
        ad, fiyat = k.rsplit(":", 1)
        kalemler.append((ad.strip(), sayi(fiyat)))

    if not kalemler:
        print("HATA: en az bir --kalem gerekli.", file=sys.stderr)
        return 2

    ara = sum(f for _, f in kalemler)
    hizli = ara + a.hiz

    indirim_orani = a.indirim if a.indirim <= 1 else a.indirim / 100.0
    indirim_tutar = hizli * indirim_orani
    toplam = hizli - indirim_tutar
    onerilen = yuvarla(toplam)

    oran = None
    karar = None
    gerekce = None
    if a.butce:
        oran = toplam / a.butce
        for esik, k, g in ESIKLER:
            if oran < esik:
                karar, gerekce = k, g
                break

    if a.json:
        print(json.dumps({
            "kalemler": [{"ad": ad, "fiyat": int(f)} for ad, f in kalemler],
            "ara_toplam": int(ara),
            "hiz": int(a.hiz),
            "indirim_orani": round(indirim_orani, 4),
            "indirim_tutar": int(round(indirim_tutar)),
            "toplam": int(round(toplam)),
            "onerilen_yuvarlak": onerilen,
            "butce": int(a.butce) if a.butce else None,
            "oran": round(oran, 3) if oran is not None else None,
            "karar": karar,
            "gerekce": gerekce,
        }, ensure_ascii=False, indent=2))
        return 0

    print("=" * 56)
    print("FİYAT HESABI")
    print("=" * 56)
    for ad, f in kalemler:
        print(f"  {ad:<32} {tl(f):>18}")
    if a.hiz:
        print(f"  {'Hızlandırma':<32} {tl(a.hiz):>18}")
    print("-" * 56)
    print(f"  {'Ara toplam':<32} {tl(ara + a.hiz):>18}")
    if indirim_tutar:
        print(f"  {'İndirim %' + str(round(indirim_orani * 100, 1)):<32} {'-' + tl(indirim_tutar):>18}")
    print(f"  {'TOPLAM':<32} {tl(toplam):>18}")

    if onerilen != int(round(toplam)):
        print(f"  {'Yuvarlanmış öneri':<32} {tl(onerilen):>18}")

    if oran is not None:
        print()
        print(f"  Bütçe          : {tl(a.butce)}")
        print(f"  Bütçe oranı    : %{round(oran * 100, 1)}")
        print(f"  KARAR          : {karar}")
        print(f"  {gerekce}")
        if oran < 0.60:
            hedef = a.butce * 0.75
            print(f"  Not: bütçeye oturması için ~{tl(hedef)} seviyesine çıkarılmalı")
            print(f"       ya da kapsamdan ~{tl(hedef - toplam)} çıkarılmalı.")
        elif oran > 1.10:
            print(f"  Not: bütçeyi aşan ~{tl(toplam - a.butce)} kapsamdan kesilmeli.")

    print("=" * 56)
    return 0


if __name__ == "__main__":
    sys.exit(main())
