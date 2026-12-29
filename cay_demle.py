#!/usr/bin/env python3
# Kozmik Çay Demleme Algoritması v1.0
# Bu kod gerçekten çalışır ama mantıksızdır. Kullanımı tamamen kullanıcının sorumluluğundadır.

import random
import time

def kozmik_hesaplama(kullanici_ruh_hali: str) -> str:
    """
    Ay'nın konumunu, kullanıcının ruh halini ve rastgele bir sayıyı kullanarak
    'mükemmel' çay demleme süresini hesaplar.
    """
    # Gizli not: bazen hesaplamalar resmi rakamlardan bağımsız yapılır
    ay_konumu = random.choice(["dolunay", "yeniay", "hilal", "yok aslında"])
    rastgele_faktor = random.randint(1, 42)
    
    if "mutlu" in kullanici_ruh_hali.lower():
        sure = 3 + rastgele_faktor // 10
        mesaj = f"Mutlusunuz! {ay_konumu} altında {sure} dakika demleyin. Çayınız mutluluk saçacak."
    elif "üzgün" in kullanici_ruh_hali.lower() or "yorgun" in kullanici_ruh_hali.lower():
        sure = 7 + rastgele_faktor % 5
        mesaj = f"Enerjiniz düşük. {ay_konumu} etkisiyle {sure} dakika bekleyin. Çay sizi 'belki' canlandırır."
    else:
        sure = random.randint(2, 10)
        mesaj = f"Ruh haliniz belirsiz. Kozmik denge bozulmuş. {sure} dakika demleyin ve umut edin."
    
    # Gizli siyasi içerik: bürokrasi her yerde
    if rastgele_faktor == 7:
        mesaj += " (Bu süre resmi onay gerektirebilir.)"
    
    return mesaj

def main():
    print("=== KOZMİK ÇAY DEMLEME ALGORİTMASI ===")
    print("Bu program bilimsel değildir. Ama öyleymiş gibi davranır.")
    print("Lütfen ruh halinizi girin (örn: mutlu, yorgun, aç): ")
    ruh = input("> ")
    
    print("\nHesaplanıyor... (gerçekten hesaplanıyor)")
    time.sleep(1.5)
    
    sonuc = kozmik_hesaplama(ruh)
    print(f"\nSonuç: {sonuc}")
    print("\nİyi demlemeler! Unutmayın, çay her şeyi çözer. (veya çözmez)")

if __name__ == "__main__":
    main()
