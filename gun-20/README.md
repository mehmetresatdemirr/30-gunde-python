# Gün 20: `turtle`, 4 satırla dev desen

Python'a dört satır yazdım, ekrana dev bir desen çizdi.

```python
import turtle
for i in range(200):
    turtle.forward(i)
    turtle.left(91)
```

Dosyanın sonunda bir de `turtle.done()` var. Çizim bitince pencere hemen kapanmasın diye.

## Ne oluyor?

- `import turtle` Python'un çizim aracını açar. Python ile birlikte gelir, ayrıca kurman gerekmez.
- `turtle.forward(i)` kalemi `i` adım ileri götürür.
- `turtle.left(91)` kalemi 91 derece sola döndürür.
- `for` bunu 200 kere yapar. `i` her turda büyüdüğü için çizgiler de uzar.

Köşeler tam 90 derece olmadığı için her tur biraz kayar. Desen bu yüzden dönüyormuş gibi görünür.

## Dünün sorusu (Gün 19)

Soru: Öğrenciler kaç kere yer değiştirdi? A) 5 B) 7

Cevap: **B) 7**

## Bugünün sorusu

91 yerine 90 yazsam ne çıkar?

- **A)** Kare
- **B)** Daire

Cevap yarın Gün 21'de.

## Kendin dene

91 yerine 121 ya da 145 yaz. Bambaşka desenler çıkıyor.

## Nasıl çalıştırılır?

```bash
python dev_desen.py
```

⬅️ [Gün 19: boy sırası](../gun-19) · ➡️ [Gün 21: cetvel yok, Python var](../gun-21)
