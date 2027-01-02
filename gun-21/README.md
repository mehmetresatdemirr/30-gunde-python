# Gün 21: cetvel yok, Python var

Cetveli unuttum, şekilleri Python'a çizdirdim. Tek sayıyı değiştirince şekil değişiyor.

```python
import turtle
kenar = 3
for i in range(kenar):
    turtle.forward(100)
    turtle.left(360 / kenar)
```

Dosyanın sonunda bir de `turtle.done()` var. Çizim bitince pencere hemen kapanmasın diye.

## Satır satır

| Satır | Ne yapar? |
|-------|-----------|
| `import turtle` | Çizim kalemini çağırır |
| `kenar = 3` | Kaç kenar olacağını tutar |
| `for i in range(kenar):` | Altındaki iki satırı her kenar için tekrarlar |
| `turtle.forward(100)` | 100 adım ileri gider, bir kenar çizer |
| `turtle.left(360 / kenar)` | Köşede sola döner |

## Neden 360 / kenar?

Şeklin etrafını dolaşıp başladığın yöne dönersen tam bir tur atmış olursun. Tam tur 360 derecedir. Bunu köşelere eşit bölersin:

| Kenar | Her köşede | Şekil |
|-------|------------|-------|
| 3 | 360 / 3 = 120 | üçgen |
| 4 | 360 / 4 = 90 | kare |
| 6 | 360 / 6 = 60 | altıgen |

## Videodaki dev çiçek

`cicek.py` aynı kodu kullanır. Kenar sayısını 3'ten 12'ye kadar artırır, sonra 60 derece dönüp bunu 6 kere tekrarlar. Videodaki renkler ve 3D görüntü sonradan eklendi, çizgilerin yolu aynı.

## Dünün sorusu (Gün 20)

Soru: 91 yerine 90 yazsam ne çıkar? A) Kare B) Daire

Cevap: **A) Kare**

Çizgiler her turda uzadığı için tek bir kare değil, içten dışa büyüyen kare bir sarmal çıkar. 91 yazınca her köşe 1 derece fazla döner, desen bu yüzden kayar.

## Bugünün sorusu

5 yazsam her köşede kaç derece döner?

- **A)** 72
- **B)** 90

Cevap yarın Gün 22'de.

## Kendin dene

`kenar = 36` ve `forward(20)` yaz. Neredeyse daire çıkıyor.

## Nasıl çalıştırılır?

```bash
python sekil_ciz.py
python cicek.py
```

⬅️ [Gün 20: dev desen](../gun-20) · ➡️ Yarın, **Gün 22**
