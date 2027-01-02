import turtle

turtle.speed(0)  # en hızlı çizim
for yaprak in range(6):
    for kenar in range(3, 13):
        for i in range(kenar):
            turtle.forward(60)
            turtle.left(360 / kenar)
    turtle.left(60)

turtle.done()  # çizim bitince pencere kapanmasın
