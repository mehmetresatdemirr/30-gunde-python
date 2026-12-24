# Gün 12: `break`, döngüden çıkış

Dün `while True` ile bilgisayar "Kalk artık!" demeyi hiç bırakmadı. Bugün ona kendi kendine durmayı öğrettim.

```python
while True:
    cevap = input("Çıkabilir miyim? ")
    if cevap == "evet":
        break
print("Yaşasın, çıkıyorum!")
```

## Ne oluyor?

- `while True` soruyu sonsuza kadar tekrar sorar.
- Cevap `"evet"` olunca `break` çalışır, döngü biter ve program alttaki `print` satırına geçer.
- Başka her cevapta soru yeniden gelir.

Örnek:

```
Çıkabilir miyim? hayır
Çıkabilir miyim? hayır
Çıkabilir miyim? evet
Yaşasın, çıkıyorum!
```

## Dünün cevabı (Gün 11)

Soru: `while True` yerine `while False` yazarsam ne olur?

**Cevap: B, hiç demez.** Koşul en başta yanlış olduğu için döngünün içi bir kere bile çalışmaz.

## Bugünün sorusu

Büyük E ile `Evet` yazarsam ne olur?

- **A)** Çıkar
- **B)** Sormaya devam eder

Cevap yarın Gün 13'te.

## Nasıl çalıştırılır?

```bash
python izin.py
```

⬅️ [Gün 11: while](../gun-11) · ➡️ [Gün 13: for + range](../gun-13)
