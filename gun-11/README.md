# Gün 11: Bilgisayarı susturamıyorum 📢

Bilgisayara "Kalk artık!" yazdırdım, başına da `while True` ekledim. Annem gibi... hiç durmadı!

```python
while True:
    print("Kalk artık!")
```

Çalıştırınca:

```
Kalk artık!
Kalk artık!
Kalk artık!
...
```

Durdurmak için **Ctrl + C** tuşlarına bas. Ekranda `KeyboardInterrupt` yazısı çıkar. Bu normal, "programı sen durdurdun" demek.

## Dünkü sorunun cevabı ✅

Gün 10'da `"HAYIR".lower()` ne verir diye sormuştum. Cevap: **B) hayir!**

Python küçültürken Türkçe kuralını bilmiyor, büyük `I` harfini `ı` değil `i` yapıyor. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`while`**: koşul doğru olduğu sürece altındaki satırları tekrarlar.
- **`True`**: "doğru" demek. Hep doğru olduğu için döngü hiç bitmez.
- **Ctrl + C**: çalışan programı durdurur.
- `while` satırının sonunda `:` olmalı, altındaki satır içeriden başlamalı.

## Nasıl çalıştırılır?

```bash
python kalk.py
```

## Kendin dene

`True` yerine `False` yazarsan ne olur? A) Bir kere der B) Hiç demez 🤔
Cevabı Gün 12'de veriyorum.

⬅️ [Gün 10: .lower()](../gun-10) · ➡️ [Gün 12: break](../gun-12)
