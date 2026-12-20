# Gün 7: Vize-final ortalama hesaplayıcı
# float = küsuratlı sayı (49.5 gibi). int sadece tam sayı alır.
# int("49.5") yazarsan program ValueError verip çöker.

vize = float(input("Vize notun? "))     # Vizeyi sor, küsuratlı sayıya çevir
final = float(input("Final notun? "))   # Finali sor

ortalama = vize * 0.4 + final * 0.6     # Vize %40, final %60
print("Ortalaman:", ortalama)
