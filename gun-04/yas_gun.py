# Gün 4: Kaç gün yaşadın?
# input() cevabı her zaman YAZI olarak alır.
# int() bu yazıyı gerçek bir SAYIYA çevirir, böylece hesap yapabiliriz.

yil = int(input("Hangi yıl doğdun? "))   # Yılı sor, sayıya çevir
print((2026 - yil) * 365, "gün yaşadın!")  # Yaşını bul, 365 ile çarp
