from pygame.examples.go_over_there import balls
from ursina import *

app = Ursina()
window.title = "Brick Breaker"
window.color = color.black

score = 0
lives = 3
game_over = False

score_text = Text(
    text=f"Score : {score}",
    position=(-0.80, 0.45),
    scale=2
)

lives_text = Text(
    text="Lives : 3",
    position=(0.55, 0.45),
    scale=2
)
message = Text(
    text="",
    origin=(0, 0),
    scale=3,
    color=color.yellow
)
paddle = Entity(
    model='cube',
    color=color.azure,
    scale=(3, 0.3, 1),
    position=(0, -4, 0),
    collider='box'
)
ball = Entity(
    model='sphere',
    color=color.red,
    scale=0.5,
    position=(0, -3.5, 0),
    collider='sphere'
)
ball.dx = 4
ball.dy = 4

colors = [
    color.blue,
    color.red,
    color.gray,
    color.yellow,
    color.green,
    color.white
]
# reset game
def reset_ball():
    ball.position = (0, -3.5, 0)
    ball.dx = 5
    ball.dy = 5
# restart game
def restart_ball():
    global scores,lives,game_over

    score = 0
    lives = 3
    game_over = False

    score_text.text="Score : 0"
    lives.text ="Lives : 3"
    message.text=""
    reset_ball()

    for brick in bricks[:]:
        destroy(brick)
        brick.clear()

    for row in range (5):
        for col in range (8):
            bricks = Entity(
                model='cube',
                scale=(1.5,0.5,1),
                color=color[row],
                position=(col * 1.8 - 6.3, 4 - row * 0.7, 0),
                collider='box'
            )
            bricks.append(bricks)

bricks = []
for row in range(5):  # row=0
    for col in range(8):  # col=0
        brick = Entity(
            model="cube",
            color=colors[row],
            scale=(1.5, 0.5, 1),
            position=(col * 1.8 - 6.3, 4 - row * 0.7, 0),
            collider='box'
        )
        bricks.append(brick)


def update():
    global score, lives, game_over
    if held_keys["left arrow"]:
        paddle.x = paddle.x - 6 * time.dt
    if held_keys["right arrow"]:
        paddle.x = paddle.x + 6 * time.dt

    paddle.x = clamp(paddle.x, -5.5, 5.5)

    ball.x = ball.x + ball.dx * time.dt
    ball.y = ball.y + ball.dy * time.dt
    # left wall
    if ball.x <= -7.5:
        ball.dx = ball.dx * -1
    # right wall
    if ball.x >= 7.5:
        ball.dx = ball.dx * -1
    # top wall
    if ball.y >= 5:
        ball.dy = ball.dy * -1
    # paddle collision
    if ball.intersects(paddle).hit and ball.dy < 0:
        ball.dy *= -1
    # brick collision
    for brick in bricks[:]:
        if ball.intersects(brick).hit:
            destroy(brick)
            bricks.remove(brick)
            ball.dy *= -1
            score += 2
            score_text.text = f"Score: {score}"
            break
    # Ball missed
    if ball.y < -5:

        lives -= 1
        lives_text.text=f"Lives: {lives}"
        if lives == 0:
            message.text = "Game Over\nPress R"
            game_over = True
        else:
            reset_ball()

EditorCamera()
app.run()

# --------------------------------

