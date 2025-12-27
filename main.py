import turtle

turtle_screen = turtle.Screen()
turtle_screen.bgcolor("black")
turtle_screen.title("Square")


turtle_instance = turtle.Turtle()
turtle_instance.color("white")

def shrinking_square(size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.left(90)
        size = size -5

shrinking_square(150)
shrinking_square(130)
shrinking_square(110)
shrinking_square(90)
shrinking_square(70)
shrinking_square(50)
shrinking_square(30)
shrinking_square(10)

turtle.done()
