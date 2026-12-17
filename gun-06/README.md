# Gün 6: Bilgisayarı hoca yaptım 🎓

Bugün bilgisayar final notuna bakıp harf notu veriyor. Yeni kelime: **`elif`**.

```python
puan = int(input("Final notun kaç? "))

if puan >= 90:
    print("AA! Bölüm birincisi misin? 🎓")
elif puan >= 60:
    print("CC, geçtin.")
elif puan >= 50:
    print("DD... şartlı geçtin 😬")
else:
    print("FF! Alttan alacaksın 😅")
```

Çalıştırınca:

```
Final notun kaç? 90
AA! Bölüm birincisi misin? 🎓
```

```
Final notun kaç? 30
FF! Alttan alacaksın 😅
```

## Dünkü sorunun cevabı ✅

Yaş olarak tam **18** yazınca ekrana `Girebilirsin!` çıkar. Çünkü koşul `yas >= 18`, yani "18 veya daha büyük". 18 de bu koşula dahil. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`elif`**: "değilse, eğer" demek. Üstteki koşul yanlışsa bir sonraki koşula bakar.
- **Birden fazla `elif` olabilir.** İstediğin kadar ekleyebilirsin.
- **Sıra önemli.** Python yukarıdan aşağı bakar ve **ilk doğru koşulda durur**. 90 yazınca `puan >= 60` da doğru, ama Python oraya hiç bakmaz, çünkü `puan >= 90`'da durmuştur.
- **`else` en sonda gelir.** Hiçbir koşul doğru değilse çalışır.

## ⚠️ Değişkenin adı neden `not` değil?

```python
not = 90
```

Program hiç çalışmaz:

```
SyntaxError: invalid syntax
```

`not` Python'da özel bir kelime ("değil" demek), değişken adı olarak kullanılamaz. Bu yüzden `puan` dedim.

## Nasıl çalıştırılır?

```bash
python harf_notu.py
```

## Kendin dene

Notun tam **50** ise ne olur? A) DD... şartlı geçtin B) FF! Alttan alacaksın 🤔
Cevabı Gün 7'de veriyorum.

> Not: Harf notu aralıkları her üniversitede farklı. Kendi okulununkine göre sayıları değiştirebilirsin.

⬅️ [Gün 5: if / else](../gun-05) · ➡️ Yarın, **Gün 7**
