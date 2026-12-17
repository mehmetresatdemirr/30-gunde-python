# Gün 3: Bilgisayar soru soruyor ❓

Bugün bilgisayar bana adımı sordu ve cevap verdi. Yine sadece iki satır:

```python
ad = input("Adın ne? ")
print("Merhaba", ad)
```

Çalıştırınca:

```
Adın ne? Ali
Merhaba Ali
```

## Dünkü sorunun cevabı ✅

`print(yas + 1)` ekrana **21** yazar. Python önce kutunun içindekini (`20`) alıyor, sonra üstüne 1 ekliyor. Bilenler, tebrikler! 🎉

## Ne öğrendim?

- **`input()`**: Parantez içindeki yazıyı ekrana soru olarak yazar ve klavyeden bir şey yazıp **Enter**'a basmanı bekler.
- **`ad = input(...)`**: Senin yazdığın cevap `ad` adlı kutuya konur. Gün 2'deki değişkenlerin aynısı. Tek fark, kutunun içini bu sefer **sen** dolduruyorsun.
- **`print("Merhaba", ad)`**: Virgülle ayırınca Python iki şeyi arasına boşluk koyarak yan yana yazar.

## 💡 İpucu

`"Adın ne? "` yazısının sonuna bir boşluk koydum. Koymasaydım cevabım soruya yapışırdı: `Adın ne?Ali`

## Nasıl çalıştırılır?

```bash
python soru_sor.py
```

## Kendin dene

Adını yazmadan direkt **Enter**'a basarsan ekranda ne çıkar? 🤔
Cevabı Gün 4'te veriyorum.

⬅️ [Gün 2: Değişkenler](../gun-02) · ➡️ [Gün 4: Kaç gün yaşadın?](../gun-04)
