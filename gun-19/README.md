# Gün 19: boy sırası, 19 günün karışımı

Sınıf karmakarışık, öğretmen yok. Beş öğrenciyi Python boy sırasına diziyor.

```python
boylar = [5, 2, 4, 1, 3]

for tur in range(4):
    for i in range(4):
        if boylar[i] > boylar[i + 1]:
            tut = boylar[i]
            boylar[i] = boylar[i + 1]
            boylar[i + 1] = tut

print(boylar)
```

## Ne oluyor?

- `boylar` listesi öğrencilerin boy numaralarını sırayla tutar.
- İçteki `for` yan yana duran iki öğrenciye bakar: `boylar[i]` ve `boylar[i + 1]`.
- Soldaki daha uzunsa (`if`) yerleri değişir. `tut`, değişirken numara kaybolmasın diye birini aklında tutar.
- Bir tur yetmez. Dıştaki `for` bunu 4 kere yapar.
- `print` son sırayı yazar: `[1, 2, 3, 4, 5]`

Bu yöntemin adı **kabarcık sıralama** (bubble sort).

## Hangi parça hangi günden?

| Parça | Gün |
|-------|-----|
| `print` | [Gün 1](../gun-01) |
| değişken (`tut`) | [Gün 2](../gun-02) |
| `if` | [Gün 5](../gun-05) |
| `for` ve `range` | [Gün 13](../gun-13) |
| iç içe `for` | [Gün 15](../gun-15) |
| liste ve `[i]` | [Gün 17](../gun-17) |

Tek küçük yenilik: `boylar[i] = ...` yazarak listedeki bir sırayı değiştirmek.

## Bugünün sorusu

Öğrenciler kaç kere yer değiştirdi?

- **A)** 5
- **B)** 7

Cevap yarın Gün 20'de.

## Kendin dene

`>` işaretini `<` yap. Sıra nasıl değişiyor?

## Nasıl çalıştırılır?

```bash
python boy_sirasi.py
```

⬅️ [Gün 18: ilk 5 adım](../gun-18) · ➡️ [Gün 20: dev desen](../gun-20)
