import turtle
import random

# Maze layout as a list of strings
maze_shape = [
    " XXXXXXXXXXXXXXXXXXXXXXXX",
    "                    XXXXX",
    "X  XXXXXXXX  XXXXXX  XXXX",
    "X       XX  XXXXXX  XXXXX",
    "X       XX  XXX        XX",
    "XXXXXX  XX  XXX        XX",
    "XXXXXX  XX  XXXXXX  XXXXX",
    "XXXXXX  XX    XXXX  XXXXX",
    "X  XXX              XXXXX",
    "X  XXX  XXXXXXXXXXXXXXXXX",
    "X         XXXXXXXXXXXXXXX",
    "X                XXXXXXXX",
    "XXXXXXXXXXXX     XXXXX  X",
    "XXXXXXXXXXXXXXX  XXXXX  X",
    "XXX  XXXXXXXXXX         X",
    "XXX                     X",
    "XXX         XXXXXXXXXXXXX",
    "XXXXXXXXXX  XXXXXXXXXXXXX",
    "XXXXXXXXXX              X",
    "XX                      X",
    "XX   XXXXXXXXXXXXX  XXXXX",
    "XX    XXXXXXXXXXXX  XXXXX",
    "XX          XXXX        X",
    "XXXX                     ",
    "XXXXXXXXXXXXXXXXXXXXXXXXX"
]

# Screen setup
screen = turtle.Screen()
screen.title("Python Turtle Maze Game")
screen.setup(600, 650)
screen.bgcolor("white")

cell_size = 25
start_x = -300
start_y = 300

coins = []
collected_coins = 0

def draw_maze():
    maze_pen = turtle.Turtle()
    maze_pen.speed(0)
    maze_pen.color("black")
    maze_pen.penup()
    
    for y, row in enumerate(maze_shape):
        for x, char in enumerate(row):
            screen_x = start_x + x * cell_size
            screen_y = start_y - y * cell_size

            if char == "X":
                draw_wall(maze_pen, screen_x, screen_y)
            else:
                maybe_add_coin(screen_x, screen_y)
    maze_pen.hideturtle()

def draw_wall(pen, x, y):
    pen.goto(x, y)
    pen.pendown()
    pen.begin_fill()
    for _ in range(4):
        pen.forward(cell_size)
        pen.right(90)
    pen.end_fill()
    pen.penup()

def maybe_add_coin(x, y):
    if random.random() < 0.1:  # 10% chance
        coin = turtle.Turtle()
        coin.shape("circle")
        coin.color("yellow")
        coin.penup()
        coin.speed(0)
        coin_x = x + (cell_size / 2)
        coin_y = y - (cell_size / 2)
        coin.goto(coin_x, coin_y)
        coins.append(coin)

def is_collision(player):
    player_x = int(player.xcor())
    player_y = int(player.ycor())
    map_x = int((player_x - start_x) / cell_size)
    map_y = int((start_y - player_y) / cell_size)
    return maze_shape[map_y][map_x] == "X"

def update_coins():
    global collected_coins
    collected_coins += 1
    coin_count.clear()
    coin_count.write(f"Coins Collected: {collected_coins}", align="center", font=("Arial", 16, "normal"))

def reset_game():
    global collected_coins, time_limit, timer_running, player, target

    for coin in coins:
        coin.hideturtle()
    coins.clear()

    collected_coins = 0
    coin_count.clear()
    coin_count.write(f"Coins Collected: {collected_coins}", align="center", font=("Arial", 16, "normal"))

    player.goto(start_x + (cell_size / 2), start_y - (cell_size / 2))
    player.setheading(90)

    target.goto(275, -275)

    time_limit = 30
    timer_running = True
    count_down()
    draw_maze()

def main():
    global coin_count, timer, timer_running, time_limit, player, target

    draw_maze()

    player = turtle.Turtle()
    player.shape("turtle")
    player.color("blue")
    player.penup()
    player.speed(0)
    player.goto(start_x + (cell_size / 2), start_y - (cell_size / 2))
    player.setheading(270)
    
    target = turtle.Turtle()
    target.shape("circle")
    target.color("red")
    target.penup()
    target.speed(0)
    target.goto(275, -275)
    
    coin_count = turtle.Turtle()
    coin_count.hideturtle()
    coin_count.penup()
    coin_count.goto(0, 300)
    coin_count.write(f"Coins Collected: {collected_coins}", align="center", font=("Arial", 16, "normal"))

    time_limit = 30
    timer_running = True
    timer = turtle.Turtle()
    timer.hideturtle()
    timer.penup()
    timer.goto(-170, 300)
    timer.write(f"Time Left: {time_limit} sec", align="center", font=("Arial", 16, "normal"))

    def count_down():
        global time_limit, timer_running
        if timer_running:
            time_limit -= 1
            timer.clear()
            if time_limit > 0:
                timer.write(f"Time Left: {time_limit} sec", align="center", font=("Arial", 16, "normal"))
                screen.ontimer(count_down, 1000)
            else:
                game_over()

    def game_over():
        global timer_running
        timer_running = False
        timer.write("Time's Up!", align="center", font=("Arial", 16, "normal"))
        answer = screen.textinput("Game Over", "Time's up! Play again? (yes/no)")
        if answer and answer.lower() == "yes":
            reset_game()
        else:
            screen.bye()

    count_down()

    def go_up():
        player.setheading(90)
        player.forward(cell_size)
        check_collisions()

    def go_down():
        player.setheading(270)
        player.forward(cell_size)
        check_collisions()

    def go_left():
        player.setheading(180)
        player.forward(cell_size)
        check_collisions()

    def go_right():
        player.setheading(0)
        player.forward(cell_size)
        check_collisions()

    def check_collisions():
        if is_collision(player):
            player.undo()
        for coin in coins:
            if player.distance(coin) < 15:
                coin.goto(1000, 1000)
                update_coins()
        if player.distance(target) < 25:
            win_game()

    def win_game():
        global collected_coins, timer_running
        timer_running = False
        answer = screen.textinput("Congratulations!", f"You reached the end! You collected {collected_coins} coins. Play again? (yes/no)")
        if answer and answer.lower() == "yes":
            reset_game()
        else:
            screen.bye()

    screen.listen()
    screen.onkey(go_up, "Up")
    screen.onkey(go_down, "Down")
    screen.onkey(go_left, "Left")
    screen.onkey(go_right, "Right")

    turtle.done()

if __name__ == "__main__":
    main()
