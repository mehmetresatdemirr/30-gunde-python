# Gün 17: liste, Minecraft çantam

Minecraft çantamda bir şey tıslıyordu. Çantayı bir listeye yazdım, Python tek tek saydı. Sonuncusu creeper çıktı.

```python
canta = ["elmas", "ekmek", "creeper"]

for esya in canta:
    print(esya)
```

## Ne oluyor?

- `canta = [...]` bir **liste** oluşturur. Liste, birden çok şeyi tek bir isimde tutar.
- Eşyalar köşeli parantezin içine yazılır, aralarına virgül konur.
- `for esya in canta:` listedeki eşyaları sırayla tek tek alır. Her turda `esya` sıradaki eşya olur.
- `print(esya)` o eşyayı ekrana yazar.

Çıktı:

```
elmas
ekmek
creeper
```

## Dünün sorusu (Gün 16)

Soru: `kalan = kalan - 1` satırını silersem ne olur?

Cevap: **B) Hep uyurum**. Sayaç hiç azalmaz, hep 5 kalır. `5 > 0` hep doğru olduğu için döngü bitmez ve `KALK!` satırına sıra gelmez. Denersen `Ctrl + C` ile durdurabilirsin.

## Bugünün sorusu

`print(canta[1])` yazarsam ne çıkar?

- **A)** elmas
- **B)** ekmek

Cevap yarın Gün 18'de.

## Kendin dene

Listeye kendi çantandan bir eşya ekle. Virgülü ve tırnakları unutma!

## Nasıl çalıştırılır?

```bash
python minecraft_cantam.py
```

⬅️ [Gün 16: geri sayan while](../gun-16) · ➡️ [Gün 18: ilk 5 adım](../gun-18)
