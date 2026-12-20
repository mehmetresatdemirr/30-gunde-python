# Gün 9: Telefon kilidi
# or = "veya". İki koşuldan BİRİ doğruysa yeter.
# and = "ve". İki koşulun İKİSİ de doğru olmalı (Gün 8).

yuz = input("Yüz tanındı mı? ")       # evet / hayır
sifre = input("Şifre doğru mu? ")     # evet / hayır

if yuz == "evet" or sifre == "evet":  # Yüz VEYA şifre doğruysa
    print("KİLİT AÇILDI")
else:                                 # İkisi de yanlışsa
    print("KİLİTLİ")
