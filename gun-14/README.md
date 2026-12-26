# Gün 14: `random`, sözlüye kim kalkacak?

Hoca sözlüye birini kaldıracak. Bu sefer numarayı Python seçiyor.

```python
import random

numara = random.randint(1, 30)
print("Tahtaya kalk:", numara)
```

## Ne oluyor?

- `import random` Python'un rastgele seçim aracını açar.
- `random.randint(1, 30)` 1 ile 30 arasında bir sayı seçer. 1 de 30 da çıkabilir.
- Seçilen sayı `numara` değişkeninde durur, `print` onu ekrana yazar.
- Her çalıştırmada sayı yeniden seçilir. Aynı numara üst üste de gelebilir.

Örnek çıktı (sende farklı olabilir):

```
Tahtaya kalk: 17
```

## Dünün sorusu (Gün 13)

Soru: Sen okulda hiç ceza yazdın mı?

Bu kişisel bir soruydu, doğru cevabı yok.

## Bugünün sorusu

Kim daha adil seçer?

- **A)** Hoca
- **B)** Python

## Kendin dene

`30` yerine kendi sınıfının mevcudunu yaz. Sonra birkaç kez çalıştır ve sana kaçıncıda sıra geldiğine bak.

## Nasıl çalıştırılır?

```bash
python sozlu.py
```

⬅️ [Gün 13: for + range](../gun-13) · ➡️ [Gün 15: iç içe for](../gun-15)
