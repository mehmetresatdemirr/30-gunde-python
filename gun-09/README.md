# Gün 9: Telefonum yüzümü tanımadı ama açıldı 📱

Telefonun kilidi aslında Python'daki `or` ile çalışıyor: yüz doğru **veya** şifre doğru. Biri yeterse kilit açılır.

```python
yuz = input("Yüz tanındı mı? ")
sifre = input("Şifre doğru mu? ")

if yuz == "evet" or sifre == "evet":
    print("KİLİT AÇILDI")
else:
    print("KİLİTLİ")
```

Çalıştırınca:

```
Yüz tanındı mı? hayır
Şifre doğru mu? evet
KİLİT AÇILDI
```

```
Yüz tanındı mı? hayır
Şifre doğru mu? hayır
KİLİTLİ
```

## Dünkü sorunun cevabı ✅

Gün 8'deki iki anahtarlı kilitte `and` yerine `or` yazarsan **tek anahtar yeter**, füze fırlar! 🚀

```python
if anahtar1 == "evet" or anahtar2 == "evet":
    print("FIRLATILDI!")
```

`or` ile iki koşuldan biri doğruysa yetiyor. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`or`**: "veya" demek. Koşullardan **biri** doğruysa sonuç doğru.
- **`and`**: "ve" demek. Koşulların **ikisi de** doğru olmalı.

| yuz | sifre | `and` | `or` |
|-----|-------|-------|------|
| evet | evet | ✅ | ✅ |
| evet | hayır | ❌ | ✅ |
| hayır | evet | ❌ | ✅ |
| hayır | hayır | ❌ | ❌ |

## Nasıl çalıştırılır?

```bash
python telefon_kilidi.py
```

## Kendin dene

Yüz sorusuna büyük harfle **Evet** yazdın, şifreye **hayır** dedin. Kilit açılır mı? A) Açılır B) Açılmaz 🤔
Cevabı Gün 10'da veriyorum.

⬅️ [Gün 8: and](../gun-08) · ➡️ [Gün 10: .lower()](../gun-10)
