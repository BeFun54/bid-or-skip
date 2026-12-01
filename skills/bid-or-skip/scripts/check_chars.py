#!/usr/bin/env python3
"""bid-or-skip — teklif metni denetleyici.

Kullanım:
    python check_chars.py teklif.txt
    python check_chars.py teklif.txt --limit 600
    type teklif.txt | python check_chars.py --limit 600
    python check_chars.py --demo

Yaptıkları:
  1. Karakter sayısı (LF ve CRLF hesabı ayrı)
  2. Sınır kontrolü
  3. Yasaklı AI kalıplarının taranması
  4. Tutulamayacak sözlerin taranması (garanti, sınırsız, kesin...)
"""

import argparse
import re
import sys

# references/writing.md ile senkron tutulmalı
YASAKLI = [
    "harika bir fikir", "bayıldım", "heyecanlandım", "heyecan verici",
    "büyük bir ilgiyle", "umarım iyisinizdir", "dört gözle",
    "vizyonunuz", "potansiyeli çok yüksek",
    "sadece ... değil", "bu bağlamda", "söz konusu",
    "kesinlikle", "garanti", "%100", "ilk sayfaya", "ilk sıraya",
    "sınırsız revizyon", "sınırsız destek",
    "her türlü sorunuz için buradayım",
]

KRIP = ["vb.", "v.s.", "gibi şeyler", "falan"]


def oku(yol):
    if yol and yol != "-":
        with open(yol, "r", encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def rapor(metin, limit):
    lf = metin.replace("\r\n", "\n").replace("\r", "\n")
    n = len(lf)
    satir_sayisi = lf.count("\n")
    crlf = n + satir_sayisi

    print("=" * 52)
    print(f"Karakter (LF)   : {n}")
    print(f"Karakter (CRLF) : {crlf}")
    print(f"Sınır           : {limit}")
    print(f"Kalan pay       : {limit - crlf}")
    print("=" * 52)

    if crlf > limit:
        print(f"❌ SINIR AŞILDI — {crlf - limit} karakter fazla (CRLF hesabıyla).")
        print("   Kırpma sırası: nezaket → örnek → süre detayı → ASLA kapsam dışı.")
    elif crlf > limit - 10:
        print("⚠️  Sınıra çok yakın. Pay bırakmak için 10-20 karakter kısalt.")
    else:
        print("✅ Sınırın içinde.")

    alt = lf.lower()
    bulunan = [k for k in YASAKLI if k in alt]

    print()
    if bulunan:
        print("⚠️  Yasaklı kalıp bulundu:")
        for k in bulunan:
            print(f"   • {k}")
    else:
        print("✅ Yasaklı kalıp yok.")

    belirsiz = [k for k in KRIP if k in alt]
    if belirsiz:
        print()
        print("⚠️  Belirsiz ifade:")
        for k in belirsiz:
            print(f"   • {k}")

    # Tutulamayacak sözler
    riskli = re.findall(r"\b(garanti|kesinlikle|%100|sınırsız)\b", alt)
    if riskli:
        print()
        print("⚠️  Tutulamayacak söz riski:", ", ".join(sorted(set(riskli))))

    print()
    return 0 if crlf <= limit else 1


DEMO = """Merhaba, projenizi büyük bir ilgiyle inceledim ve harika bir fikir!
7 sayfa kurumsal site, panel ve SEO dahil her şeyi kesinlikle garanti ederim.
6.500 TL / 21 gün. Her türlü sorunuz için buradayım."""


def main():
    p = argparse.ArgumentParser(description="Teklif metni denetleyici")
    p.add_argument("dosya", nargs="?", help="metin dosyası (yoksa stdin)")
    p.add_argument("--limit", type=int, default=600, help="karakter sınırı (varsayılan 600)")
    p.add_argument("--demo", action="store_true", help="örnek metinle dene")
    a = p.parse_args()

    metin = DEMO if a.demo else oku(a.dosya)
    if not metin.strip():
        print("Boş metin.", file=sys.stderr)
        return 2
    return rapor(metin, a.limit)


if __name__ == "__main__":
    sys.exit(main())
