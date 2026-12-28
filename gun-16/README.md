# Gün 16: geri sayan while, beş dakika daha

Annem beni uyandıramadı, Python uyandırdı. "Beş dakika daha" dedim, o da saymaya başladı.

```python
kalan = 5
while kalan > 0:
    print(kalan, "dakika daha")
    kalan = kalan - 1
print("KALK!")
```

## Ne oluyor?

- `kalan = 5` sayacı kurar.
- `while kalan > 0:` sayaç 0'dan büyük oldukça içerideki satırları tekrarlar.
- `kalan = kalan - 1` her turda sayacı 1 azaltır.
- Sayaç 0 olunca döngü biter ve `KALK!` yazılır. `print("KALK!")` içeriden başlamadığı için yalnızca bir kere çalışır.

Çıktı:

```
5 dakika daha
4 dakika daha
3 dakika daha
2 dakika daha
1 dakika daha
KALK!
```

Bu kod gerçekten beş dakika beklemez, satırları bir anda yazar.

## Dünün sorusu (Gün 15)

Soru: Çarpım tablosu kodu ekrana kaç satır yazar?

Cevap: **B) 100**. Dıştaki döngü 10 kere, her birinde içteki döngü de 10 kere döner: 10 x 10 = 100.

## Bugünün sorusu

`kalan = kalan - 1` satırını silersem ne olur?

- **A)** Uyanırım
- **B)** Hep uyurum

Cevap yarın Gün 17'de.

## Kendin dene

`5` yerine `10` yaz. Kaç satır sonra kalkıyorsun?

## Nasıl çalıştırılır?

```bash
python bes_dakika_daha.py
```

⬅️ [Gün 15: iç içe for](../gun-15) · ➡️ [Gün 17: liste](../gun-17)
