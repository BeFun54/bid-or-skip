#!/usr/bin/env python3
"""bid-or-skip — profil doğrulayıcı.

PyYAML gerektirmez. profile.yaml'ın yapısını satır bazında denetler.

Kullanım:
    python profile_check.py profile/profile.yaml
    python profile_check.py profile.yaml --json

Kontroller:
  1. dogrulandi: true var mı  (yoksa fiyat üretilmez)
  2. Zorunlu üst alanlar
  3. Her pakette ad / fiyat / gun / kapsam / revizyon
  4. Sayısal alanlar ve makul aralıklar
  5. Yer tutucu metin kalıntısı ("Örnek", "<", "...", "TODO")
  6. asla listesi boş mu

Çıkış kodu: 0 = sorun yok, 1 = hata var (fiyat üretilmemeli)
"""

import argparse
import json
import re
import sys

ILAN_RE = re.compile(r"^(\s*)-\s*ilan:\s*(.+?)\s*$")
AD_RE = re.compile(r"^(\s*)-\s*ad:\s*(.+?)\s*$")
KEY_RE = re.compile(r"^(\s*)([a-z_]+):\s*(.*)$")

ZORUNLU_UST = ["satici", "para_birimi", "paketler"]
ZORUNLU_PAKET = ["ad", "fiyat", "gun", "kapsam", "revizyon"]

YER_TUTUCU = ["<", ">", "...", "todo", "lorem", "xxxx", "000", "fiyat girin", "ad girin"]


def temizle(satir):
    return satir.split("#", 1)[0].rstrip() if satir.lstrip().startswith("#") else satir.rstrip()


def ayristir(metin):
    """Yalnızca ihtiyacımız olan alanları çıkarır."""
    satirlar = [temizle(s) for s in metin.replace("\r\n", "\n").split("\n")]
    satirlar = [s for s in satirlar if s.strip() and not s.lstrip().startswith("#")]

    ust = {}
    paketler = []

    bolum = None            # en son görülen 0 girintili anahtar
    mevcut_paket = None
    paket_indent = None
    mevcut_ilan = None

    for no, s in enumerate(satirlar, 1):
        m = KEY_RE.match(s)

        # 0 girintili anahtar → yeni bölüm başlıyor
        if m and len(m.group(1)) == 0:
            anahtar = m.group(2)
            deger = m.group(3).strip().strip('"').strip("'")
            if anahtar not in ust:
                ust[anahtar] = deger
            bolum = anahtar
            if mevcut_paket is not None:
                paketler.append(mevcut_paket)
                mevcut_paket = None
            continue

        # paketler bölümü dışındaki hiçbir şey paket sayılmaz
        if bolum != "paketler":
            continue

        m = ILAN_RE.match(s)
        if m:
            mevcut_ilan = m.group(2).strip().strip('"').strip("'")
            if mevcut_paket is not None:
                paketler.append(mevcut_paket)
                mevcut_paket = None
            continue

        m = AD_RE.match(s)
        if m:
            if mevcut_paket is not None:
                paketler.append(mevcut_paket)
            paket_indent = len(m.group(1))
            mevcut_paket = {
                "_satir": no,
                "_ilan": mevcut_ilan,
                "ad": m.group(2).strip().strip('"').strip("'"),
            }
            continue

        m = KEY_RE.match(s)
        if not m:
            continue

        girinti, anahtar, deger = len(m.group(1)), m.group(2), m.group(3).strip()
        if (mevcut_paket is not None and paket_indent is not None
                and girinti > paket_indent and anahtar not in mevcut_paket):
            mevcut_paket[anahtar] = deger.strip('"').strip("'")

    if mevcut_paket is not None:
        paketler.append(mevcut_paket)

    return ust, paketler


def sayi_mi(deger):
    try:
        return float(str(deger).replace(".", "").replace(",", "."))
    except (TypeError, ValueError):
        return None


def denetle(ust, paketler):
    hatalar, uyarilar = [], []

    # 1. onay
    if str(ust.get("dogrulandi", "")).lower() not in ("true", "evet", "1"):
        hatalar.append("dogrulandi: true yok — onaylanmamış profille fiyat üretilmez "
                       "(bkz. references/profile-setup.md)")

    # 2. üst alanlar
    for k in ZORUNLU_UST:
        if k not in ust:
            hatalar.append(f"Eksik üst alan: {k}")
        elif k != "paketler" and not str(ust[k]).strip():
            hatalar.append(f"Boş üst alan: {k}")

    satici = str(ust.get("satici", "")).lower()
    if "ornek" in satici or "örnek" in satici:
        hatalar.append("satici hâlâ 'örnek' — kendi profilinle doldur")

    if "asla" not in ust:
        uyarilar.append("asla: listesi yok — skill ölümcül işaretleri kullanamaz")

    # 3. paketler
    if not paketler:
        hatalar.append("Hiç paket bulunamadı (paketler: altında '- ad:' blokları olmalı)")

    for p in paketler:
        etiket = f"[{p.get('_ilan', '?')} / {p.get('ad', '?')}] satır {p.get('_satir', '?')}"

        for k in ZORUNLU_PAKET:
            if k not in p or not str(p[k]).strip():
                hatalar.append(f"{etiket}: eksik alan '{k}'")

        fiyat = sayi_mi(p.get("fiyat"))
        gun = sayi_mi(p.get("gun"))
        rev = sayi_mi(p.get("revizyon"))

        if fiyat is None:
            hatalar.append(f"{etiket}: fiyat sayı değil ({p.get('fiyat')!r})")
        elif fiyat <= 0:
            hatalar.append(f"{etiket}: fiyat 0 veya negatif")
        elif fiyat < 50:
            uyarilar.append(f"{etiket}: fiyat çok düşük ({int(fiyat)} ₺)")

        if gun is None:
            hatalar.append(f"{etiket}: gun sayı değil ({p.get('gun')!r})")
        elif gun <= 0:
            hatalar.append(f"{etiket}: gun 0 veya negatif")

        if rev is None:
            uyarilar.append(f"{etiket}: revizyon sayı değil ({p.get('revizyon')!r})")

        if fiyat and gun:
            gunluk = fiyat / gun
            if gunluk < 100:
                uyarilar.append(
                    f"{etiket}: günlük {int(gunluk)} ₺ — bu fiyat sürdürülemez olabilir")

        # 4. yer tutucu
        kapsam = str(p.get("kapsam", "")).lower()
        for y in YER_TUTUCU:
            if y in kapsam:
                uyarilar.append(f"{etiket}: kapsamda yer tutucu metin olabilir ({y!r})")

    return hatalar, uyarilar


def main():
    ap = argparse.ArgumentParser(description="profile.yaml doğrulayıcı")
    ap.add_argument("dosya", help="profile.yaml yolu")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    try:
        with open(a.dosya, "r", encoding="utf-8") as f:
            metin = f.read()
    except OSError as e:
        print(f"Dosya açılamadı: {e}", file=sys.stderr)
        return 1

    ust, paketler = ayristir(metin)
    hatalar, uyarilar = denetle(ust, paketler)

    if a.json:
        print(json.dumps({
            "dosya": a.dosya,
            "paket_sayisi": len(paketler),
            "ilanlar": sorted({p.get("_ilan") for p in paketler if p.get("_ilan")}),
            "hatalar": hatalar,
            "uyarilar": uyarilar,
            "gecerli": not hatalar,
        }, ensure_ascii=False, indent=2))
        return 1 if hatalar else 0

    print("=" * 56)
    print(f"PROFİL: {a.dosya}")
    print(f"Paket : {len(paketler)}")
    ilanlar = sorted({p.get("_ilan") for p in paketler if p.get("_ilan")})
    print(f"İlan  : {', '.join(ilanlar) if ilanlar else '-'}")
    print("=" * 56)

    if hatalar:
        print(f"\n❌ {len(hatalar)} hata — bu profille fiyat üretilmez:")
        for h in hatalar:
            print(f"   • {h}")
    else:
        print("\n✅ Profil geçerli.")

    if uyarilar:
        print(f"\n⚠️  {len(uyarilar)} uyarı:")
        for u in uyarilar:
            print(f"   • {u}")

    print()
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main())
