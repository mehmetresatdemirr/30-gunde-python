# Gün 10: Erişim reddedildi
# Python için "Evet" ve "evet" iki ayrı kelime.
# .lower() yazıdaki bütün harfleri küçültür.

cevap = input("Girmek istiyor musun? ").lower()  # Evet, EVET, eVeT -> evet

if cevap == "evet":
    print("ERİŞİM ONAYLANDI")
else:
    print("ERİŞİM REDDEDİLDİ")
