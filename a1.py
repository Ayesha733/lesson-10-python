import turtle
turtle.Screen().bgcolor("pink")
turtle.Screen().setup(500,500)
turtle.Screen ().title("Turtle")
poly=turtle.turtle()
side=8
len=100
a=360/side
for i in range(side):
    poly.forward(len)
poly.right(a)

turtle.done()