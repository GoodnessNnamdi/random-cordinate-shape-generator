import turtle
import random


# screen = turtle.Screen()
# screen.bgcolor("white")

class Square:
    def __init__(self, size, color, x, y):
        self.size = size
        self.color = color
        self.x = x
        self.y = y
        
        self.pen = turtle.Turtle()
        self.pen.speed(0)
        self.pen.pensize(3)
        self.pen.hideturtle()

    def draw(self):
        
        self.pen.penup()
        self.pen.goto(self.x, self.y)
        self.pen.pendown()

        self.pen.color(self.color)
        self.pen.fillcolor(self.color)

        self.pen.begin_fill()

        for _ in range(4):
            self.pen.forward(self.size)
            self.pen.left(90)

        self.pen.end_fill()

        
colors = [
    "red",
    "blue",
    "green",
    "yellow",
    "orange",
    "purple",
    "pink",
    "cyan",
    "brown",
    "gold"
]

while True:
    
    try:
        
        n = int(input("How many squares do you want? "))
        
        for _ in range(n):
            
            size = random.randint(20, 100)

            color = random.choice(colors)

            x = random.randint(-300, 300)
            y = random.randint(-250, 250)

            square = Square(size, color, x, y)

            square.draw()

        turtle.done()

        
    except ValueError:
        print("Invalid input. Try again")
        continue
    
    break
