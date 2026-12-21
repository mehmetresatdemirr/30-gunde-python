# Gün 10: "Evet" yazdım, bilgisayar beni reddetti 🚫

Python için `"Evet"` ile `"evet"` iki ayrı kelime. Tek bir büyük harf yüzünden kapıda kalabilirsin. Çözüm: `.lower()`.

```python
cevap = input("Girmek istiyor musun? ").lower()

if cevap == "evet":
    print("ERİŞİM ONAYLANDI")
else:
    print("ERİŞİM REDDEDİLDİ")
```

Çalıştırınca:

```
Girmek istiyor musun? Evet
ERİŞİM ONAYLANDI
```

```
Girmek istiyor musun? belki
ERİŞİM REDDEDİLDİ
```

## Dünkü sorunun cevabı ✅

Gün 9'da yüz sorusuna büyük harfle **Evet**, şifreye **hayır** yazdık. Cevap: **B) Açılmaz!** 🔒

`"Evet" == "evet"` yanlış, çünkü büyük E ile küçük e farklı. Şifre de yanlış olduğu için `or` iki tarafta da doğru bulamıyor. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`.lower()`**: yazıdaki bütün harfleri küçültür.
- **`.upper()`**: tam tersi, bütün harfleri büyütür.
- Baştaki nokta "bu yazıya şunu uygula" demek.

| Yazdığın | `.lower()` sonrası |
|----------|--------------------|
| Evet | evet |
| EVET | evet |
| eVeT | evet |

## Nasıl çalıştırılır?

```bash
python erisim.py
```

## Kendin dene

Büyük harflerle **HAYIR** yazarsan `.lower()` bunu neye çevirir? A) hayır B) hayir 🤔
Cevabı Gün 11'de veriyorum.

⬅️ [Gün 9: or](../gun-09) · ➡️ Yarın, **Gün 11**
