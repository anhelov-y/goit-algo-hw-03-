import turtle

def koch_line(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)
        t.right(120)
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)

def draw_snowflake(level):
    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-150, 50)
    t.pendown()

    for _ in range(3):
        koch_line(t, 300, level)
        t.right(120)

    turtle.done()

if __name__ == "__main__":
    try:
        lvl = int(input("Введіть рівень рекурсії (0-6): "))
    except:
        lvl = 2  # запасний варіант

    draw_snowflake(lvl)
