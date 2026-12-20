# Gün 7: Final notuma 49.5 yazınca program çöktü 💥

Vize-final ortalamamı hesaplayan bir program yazdım. Finale **49.5** yazınca program çöktü. Sebebi `int`: sadece tam sayı alıyor. Çözüm **`float`**, yani küsuratlı sayı.

```python
vize = float(input("Vize notun? "))
final = float(input("Final notun? "))

ortalama = vize * 0.4 + final * 0.6
print("Ortalaman:", ortalama)
```

Çalıştırınca:

```
Vize notun? 60
Final notun? 49.5
Ortalaman: 53.7
```

## Dünkü sorunun cevabı ✅

Notun tam **50** ise cevap **A) DD... şartlı geçtin**. Koşul `puan >= 50`, yani "50 veya üstü". 50, 50'ye eşit olduğu için bu satır çalışır. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`int`**: tam sayı (49, 60). `int("49.5")` hata verir.
- **`float`**: küsuratlı sayı (49.5, 53.7). Python'da küsurat için virgül değil **nokta** kullanılır.
- **`*`**: çarpma. `vize * 0.4` vizenin %40'ı demek.

## ⚠️ int ile 49.5 yazarsan

```python
final = int(input("Final notun? "))
```

```
Final notun? 49.5
ValueError: invalid literal for int() with base 10: '49.5'
```

## Nasıl çalıştırılır?

```bash
python ortalama.py
```

## Kendin dene

Kendi vize ve final notunu yaz. Ortalaman kaç çıktı? 🤔

> Not: Vize %40, final %60 oranı her üniversitede aynı değil. Kendi okulunun oranına göre sayıları değiştirebilirsin.

⬅️ [Gün 6: elif](../gun-06) · ➡️ [Gün 8: and](../gun-08)
