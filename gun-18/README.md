# Gün 18: 17 günde öğrendiklerim, ilk 5 adım

17 gün önce kodlama bilmiyordum. Bugün yeni konu yok, sıfırdan başlayanlar için kısa bir yol var.

| Adım | Komut | Ne yapar? | Hangi gün? |
|------|-------|-----------|------------|
| 1 | `print` | Ekrana yazdırır | [Gün 1](../gun-01) |
| 2 | `input` | Soru sorar | [Gün 3](../gun-03) |
| 3 | `if` | Karar verir | [Gün 5](../gun-05) |
| 4 | `while` | Tekrarlar | [Gün 11](../gun-11) |
| 5 | liste | Birden çok şeyi bir arada saklar | [Gün 17](../gun-17) |

Beşi bir arada:

```python
adimlar = ["print", "input", "if", "while", "liste"]

while True:
    cevap = input("Hazır mısın? ")
    if cevap == "evet":
        print(adimlar)
        break
```

## Ne oluyor?

- `adimlar = [...]` beş adımı bir listede saklar.
- `while True:` soruyu durdurulana kadar tekrarlar.
- `input` soruyu sorar, `if` cevabın `evet` olup olmadığına bakar.
- Cevap `evet` ise `print` listeyi yazar, `break` döngüyü bitirir.

Örnek:

```
Hazır mısın? hayır
Hazır mısın? evet
['print', 'input', 'if', 'while', 'liste']
```

## Dünün sorusu (Gün 17)

Soru: `print(canta[1])` yazarsam ne çıkar?

Cevap: **B) ekmek**. Python saymaya 0'dan başlar. `canta[0]` elmas, `canta[1]` ekmek, `canta[2]` creeper olur.

## Bugünün sorusu

Sen kaçıncı adımdasın? Instagram'da yoruma rakamını yaz.

## Kendin dene

`"evet"` yerine kendi şifreni yaz. Doğru yazana kadar sormaya devam edecek.

## Nasıl çalıştırılır?

```bash
python ilk_bes_adim.py
```

⬅️ [Gün 17: liste](../gun-17) · ➡️ [Gün 19: boy sırası](../gun-19)
