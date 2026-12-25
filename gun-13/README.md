# Gün 13: `for` ve `range`, 100 kere ceza

Öğretmenim "Derste konuşmayacağım" cümlesini 100 kere yazdırırdı. Bugün aynı cezayı iki satırla yazdım.

```python
for i in range(100):
    print("Derste konuşmayacağım")
```

## Ne oluyor?

- `range(100)` kaç tur atılacağını söyler: 100.
- `for` altındaki satırı her turda yeniden çalıştırır.
- `i` kaçıncı turda olduğumuzu tutar. Saymaya 0'dan başlar, 99'da biter. Toplam yine 100 tur.
- `while True` kendi kendine durmuyordu. `for` ise turlar bitince kendiliğinden durur.

Çıktı:

```
Derste konuşmayacağım
Derste konuşmayacağım
Derste konuşmayacağım
...
```

## Dünün cevabı (Gün 12)

Soru: Büyük E ile `Evet` yazarsam ne olur?

**Cevap: B, sormaya devam eder.** Python büyük ve küçük harfi ayrı görür. `"Evet"` ile `"evet"` eşit olmadığı için `break` çalışmaz. Çözümü Gün 10'daki `.lower()`.

## Bugünün sorusu

Sen okulda hiç ceza yazdın mı?

- **A)** Evet
- **B)** Hayır

## Kendin dene

`100` yerine `1000` yaz. Sonra `print` içine `i` koy ve sayının kaçtan başladığına bak.

## Nasıl çalıştırılır?

```bash
python ceza.py
```

⬅️ [Gün 12: break](../gun-12) · ➡️ [Gün 14: random](../gun-14)