import turtle
kenar = 3
for i in range(kenar):
    turtle.forward(100)
    turtle.left(360 / kenar)

turtle.done()  # çizim bitince pencere kapanmasın
