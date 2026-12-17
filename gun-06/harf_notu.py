# Gün 6: Bilgisayarı hoca yaptım
# elif = "değilse, eğer". if doğru değilse sıradaki koşula bakar.
# İstediğin kadar elif ekleyebilirsin. Python yukarıdan aşağı bakar,
# ilk doğru koşulda durur, altındakilere hiç bakmaz.

puan = int(input("Final notun kaç? "))   # Notu sor, sayıya çevir

if puan >= 90:                           # 90 veya üstü
    print("AA! Bölüm birincisi misin? 🎓")
elif puan >= 60:                         # Değilse, 60 veya üstü
    print("CC, geçtin.")
elif puan >= 50:                         # Değilse, 50 veya üstü
    print("DD... şartlı geçtin 😬")
else:                                    # Hiçbiri değilse
    print("FF! Alttan alacaksın 😅")
