# Gün 5: Bilgisayarı kapıcı yaptım 🚪

Bugün bilgisayara karar verdirdim. Yaşını soruyor, 18'den küçüksen içeri almıyor:

```python
yas = int(input("Yaşın? "))

if yas >= 18:
    print("Girebilirsin!")
else:
    print("Büyüyünce gel!")
```

Çalıştırınca:

```
Yaşın? 20
Girebilirsin!
```

```
Yaşın? 17
Büyüyünce gel!
```

## Dünkü sorunun cevabı ✅

`print("20" * 3)` ekrana `202020` yazar. `"20"` tırnak içinde olduğu için sayı değil **yazı**. Yazıyı bir sayıyla çarpmak "bu yazıyı o kadar kez yan yana koy" demek. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`if`**: "eğer" demek. `if` satırındaki koşul doğruysa altındaki satır çalışır.
- **`else`**: "değilse" demek. Koşul yanlışsa bu kısım çalışır.
- **`>=`**: "büyük veya eşit". Diğerleri: `>` büyük, `<` küçük, `<=` küçük veya eşit, `==` eşit, `!=` eşit değil.
- **Girinti**: `print` satırları 4 boşluk içeride. Python hangi satırın `if`'e ait olduğunu girintiden anlıyor.

## ⚠️ İki noktayı unutursan

```python
if yas >= 18
    print("Girebilirsin!")
```

Program hiç çalışmaz:

```
SyntaxError: expected ':'
```

`if` ve `else` satırlarının sonuna `:` koymak zorunlu.

## Nasıl çalıştırılır?

```bash
python kapici.py
```

## Kendin dene

Yaş olarak tam **18** yazarsan ne olur? A) Girebilirsin! B) Büyüyünce gel! 🤔
Cevabı Gün 6'da veriyorum.

⬅️ [Gün 4: int()](../gun-04) · ➡️ Yarın, **Gün 6**
