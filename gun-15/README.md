# Gün 15: döngü içinde döngü, çarpım tablosu

İlkokulda çarpım tablosunda yedilerde kalmıştım. Bugün tablonun hepsini üç satırla yazdırdım.

```python
for i in range(1, 11):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
```

## Ne oluyor?

- Dıştaki `for` sayıyı seçer: `i` önce 1, sonra 2, en son 10 olur.
- İçteki `for` o sayıyı 1'den 10'a kadar çarpar. `j` 10'a ulaşınca iç döngü biter ve `i` bir sonraki sayıya geçer.
- `range(1, 11)` 1'den başlar, 11'e gelmeden durur. Yani 1'den 10'a kadar sayar.
- İçteki `for` bir kademe, `print` iki kademe içeriden başlar. Python neyin neyin içinde olduğunu bu boşluklardan anlar.

Çıktının başı:

```
1 x 1 = 1
1 x 2 = 2
1 x 3 = 3
...
```

## Dünün sorusu (Gün 14)

Soru: Sözlüye kalkacak kişiyi kim daha adil seçer, hoca mı Python mı?

Bu bir fikir sorusuydu. Kod tarafında `random.randint(1, 30)` her numaraya eşit şans verir. Yine de aynı numara üst üste çıkabilir.

## Bugünün sorusu

Bu kod ekrana kaç satır yazar?

- **A)** 20
- **B)** 100

Cevap yarın Gün 16'da.

## Kendin dene

İki `11`'i de `6` yap. Tablo nerede bitiyor?

## Nasıl çalıştırılır?

```bash
python carpim_tablosu.py
```

⬅️ [Gün 14: random](../gun-14) · ➡️ [Gün 16: geri sayan while](../gun-16)
