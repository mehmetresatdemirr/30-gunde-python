boylar = [5, 2, 4, 1, 3]

for tur in range(4):
    for i in range(4):
        if boylar[i] > boylar[i + 1]:
            tut = boylar[i]
            boylar[i] = boylar[i + 1]
            boylar[i + 1] = tut

print(boylar)
