# Gün 4: Kaç gün yaşadın? 🎂

Bugün bilgisayara doğduğum yılı yazdım, o da kaç gün yaşadığımı hesapladı. Yine iki satır:

```python
yil = int(input("Hangi yıl doğdun? "))
print((2026 - yil) * 365, "gün yaşadın!")
```

Çalıştırınca:

```
Hangi yıl doğdun? 2006
7300 gün yaşadın!
```

## Dünkü sorunun cevabı ✅

Adını yazmadan direkt **Enter**'a basarsan ekranda sadece `Merhaba` yazar. Çünkü `ad` kutusu boş kalır, Python da boş kutunun içindekini (hiçbir şey) yazar. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`int()`**: `input()` cevabı her zaman **yazı** olarak alır. Senin için `2006` bir sayı ama Python için `"2"`, `"0"`, `"0"`, `"6"` harfleri. `int()` bu yazıyı gerçek bir sayıya çevirir.
- **`2026 - yil`**: Doğduğun yılı bu yıldan çıkarınca yaşını buluyoruz.
- **`* 365`**: Python'da çarpma işareti `*`. Yaşı 365 ile çarpınca gün sayısı çıkıyor.

## ⚠️ int yazmayı unutursan

```python
yil = input("Hangi yıl doğdun? ")
print((2026 - yil) * 365)
```

Program çöker:

```
TypeError: unsupported operand type(s) for -: 'int' and 'str'
```

Yani: "Sayıdan (`int`) yazı (`str`) çıkaramam." Python bir sayıdan bir yazıyı çıkaramaz.

## 💡 Not

Hesap yaklaşık: doğum ayını bilmiyoruz, artık yılları da (366 gün) saymıyoruz. Tam gün sayısını ilerleyen günlerde tarihlerle hesaplayacağız.

## Nasıl çalıştırılır?

```bash
python yas_gun.py
```

## Kendin dene

`print("20" * 3)` ekrana ne yazar? 🤔
Cevabı Gün 5'te veriyorum.

⬅️ [Gün 3: input()](../gun-03) · ➡️ Yarın, **Gün 5**
