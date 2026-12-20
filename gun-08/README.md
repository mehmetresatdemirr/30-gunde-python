# Gün 8: Bu butona tek başına basamazsın 🔴

Filmlerdeki füze butonlarında iki anahtar var ve ikisi aynı anda çevrilmeli. Python'da bunun adı **`and`**.

```python
anahtar1 = input("1. anahtar? ")
anahtar2 = input("2. anahtar? ")

if anahtar1 == "evet" and anahtar2 == "evet":
    print("FIRLATILDI!")
else:
    print("KİLİTLİ")
```

Çalıştırınca:

```
1. anahtar? evet
2. anahtar? evet
FIRLATILDI!
```

```
1. anahtar? evet
2. anahtar? hayır
KİLİTLİ
```

## Ne öğrendim?

- **`and`**: "ve" demek. İki koşulun **ikisi de** doğruysa sonuç doğru.
- **`==`**: "eşit mi?" diye sorar. Tek `=` değer atar, çift `==` karşılaştırır.
- 🔐 Aynı mantık şifre ekranlarında da var: kullanıcı adı **ve** şifre doğruysa girersin.

## Nasıl çalıştırılır?

```bash
python iki_anahtar.py
```

## Kendin dene

`and` yerine `or` yazarsam ne olur? 🤔
Cevabı Gün 9'da veriyorum.

⬅️ [Gün 7: float](../gun-07) · ➡️ [Gün 9: or](../gun-09)
