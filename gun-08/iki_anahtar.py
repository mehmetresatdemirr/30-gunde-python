# Gün 8: İki anahtarlı kilit
# and = "ve". İki koşulun İKİSİ de doğruysa çalışır.
# Biri bile yanlışsa çalışmaz.

anahtar1 = input("1. anahtar? ")        # evet / hayır
anahtar2 = input("2. anahtar? ")        # evet / hayır

if anahtar1 == "evet" and anahtar2 == "evet":   # İkisi de çevrildiyse
    print("FIRLATILDI!")
else:                                           # Biri bile eksikse
    print("KİLİTLİ")
