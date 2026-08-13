#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Varoluşsal Kriz Makinesi
Hayatınızın anlamını sorgulatmak için özenle tasarlanmış bilimsel bir araç.
"""

import time
import random
import sys

def yavas_yaz(metin, gecikme=0.03):
    """Dramatik etki için yavaş yazdır."""
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(gecikme)
    print()

def dramatik_bekle(saniye=2):
    """Hayatın boşluğunu hissettiren bekleme."""
    for _ in range(saniye):
        print(".", end="", flush=True)
        time.sleep(1)
    print()

KRIZLER = [
    "{isim}... Bugün {aktivite} yaptın. Yıldızlar doğdu, galaksiler çarpıştı, kara delikler her şeyi yuttu... Sen ise {aktivite} yaptın. Ve bu, aslında her şeyin özeti.",
    "{isim}, düşün bir an. 13.8 milyar yıl geçti Big Bang'den bu yana. Sen ise şu an buradasın ve {aktivite} ile meşgulsün. Evren seni fark etmiyor bile.",
    "Biliyor musun {isim}? Bir gün her şey bitecek. Güneş genişleyecek, dünya yok olacak. Senin {aktivite} yapman o günü değiştirmeyecek. Hiçbir şey değiştirmeyecek.",
    "{isim}... Senin varoluşun, koskoca bir rastgeleliğin ürünü. Atomlar bir araya geldi, sen oldun. Bir gün dağılacaklar. {aktivite} yapmak bu gerçeği değiştirmez.",
    "Hayat kısa {isim}. Çok kısa. Sen {aktivite} yaparken bir yerlerde biri ağlıyor, biri gülüyor, biri ölüyor. Sen ise sadece {aktivite} yapıyorsun. Ne kadar da... normal.",
    "{isim}, şu an bu satırları okurken bile zaman geçiyor. Geri gelmeyecek. {aktivite} yaptığın o anlar da geri gelmeyecek. Hiçbir şey geri gelmeyecek.",
    "Belki de her şey bir simülasyon {isim}. Belki de değil. Fark etmez. Çünkü sen yine de {aktivite} yapıyorsun. Ve bu, simülasyonun da anlamsız olduğunu gösteriyor.",
]

def ana():
    print("=" * 60)
    yavas_yaz("  ABARTILI VAROLUŞSAL KRİZ MAKİNESİ v1.0")
    print("=" * 60)
    print()
    yavas_yaz("Hoş geldin, zavallı ölümlü...")
    print()

    isim = input("Adın nedir? (veya takma adın): ").strip() or "Adsız Ruh"
    aktivite = input("Bugün ne yaptın / ne yapıyorsun?: ").strip() or "hiçbir şey"

    print()
    yavas_yaz("Analiz ediliyor...")
    dramatik_bekle(3)
    yavas_yaz("Varoluşsal hesaplamalar yapılıyor...")
    dramatik_bekle(2)
    yavas_yaz("Evrenin umursamazlık katsayısı ölçülüyor...")
    dramatik_bekle(2)

    kriz = random.choice(KRIZLER).format(isim=isim, aktivite=aktivite)
    print()
    print("-" * 60)
    yavas_yaz(kriz, gecikme=0.04)
    print("-" * 60)
    print()

    yavas_yaz("Kriz başarıyla üretildi.")
    yavas_yaz("Şimdi bir süre boş bakabilirsin.")
    print()
    yavas_yaz("İyi günler... veya ne kalıysa.")
    print()
    print("(Programı kapatmak için Enter'a bas)")
    input()

if __name__ == "__main__":
    try:
        ana()
    except KeyboardInterrupt:
        print("\n\nKaçış yok. Ama yine de çıktın. Tebrikler?")
