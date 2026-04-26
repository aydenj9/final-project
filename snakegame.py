import pygame as pg
from random import randrange

pg.init()

WINDOW = 1000
TILE_SIZE = 50
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE)
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]

snake = pg.Rect([0,0, TILE_SIZE - 2, TILE_SIZE - 2])
snake.center = get_random_position()
length = 1
segments = [snake.copy()]
snake_dir = (0,0)

time, time_step = 0, 110

food = snake.copy()
food.center = get_random_position()

screen = pg.display.set_mode([WINDOW] * 2)
clock = pg.time.Clock()

dirs = {pg.K_w: 1,pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}

font = pg.font.SysFont(None, 50)
game_over = False

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            exit()

        if event.type == pg.KEYDOWN:
            if game_over:
                # restart
                snake.center, food.center = get_random_position(), get_random_position()
                length, snake_dir = 1, (0,0)
                segments = [snake.copy()]
                game_over = False

            if event.key == pg.K_w:
                snake_dir = (0, -TILE_SIZE)
            if event.key == pg.K_s:
                snake_dir = (0, TILE_SIZE)
            if event.key == pg.K_a:
                snake_dir = (-TILE_SIZE, 0)
            if event.key == pg.K_d:
                snake_dir = (TILE_SIZE, 0)

    screen.fill('black')

    if not game_over:
        # check borders
        if snake.left < 0 or snake.right > WINDOW or snake.top < 0 or snake.bottom > WINDOW:
            game_over = True

        # check self eating
        if pg.Rect.collidelist(snake, segments[:-1]) != -1:
            game_over = True

        # check food
        if snake.center == food.center:
            food.center = get_random_position()
            length += 1

        # draw food
        pg.draw.rect(screen, 'PURPLE', food)

        # draw snake
        [pg.draw.rect(screen, 'GREEN', segment) for segment in segments]

        # move snake
        snake.move_ip(snake_dir)
        segments.append(snake.copy())
        segments = segments[-length:]

        # SCOREBOARD
        score_text = font.render(f"Score: {length - 1}", True, "PURPLE")
        screen.blit(score_text, (10, 10))

    else:
        # DEATH SCREEN
        text1 = font.render("LOL You died :(", True, "purple")
        text2 = font.render("Press any key to restart", True, "purple")

        screen.blit(text1, (WINDOW//2 - text1.get_width()//2, WINDOW//2 - 40))
        screen.blit(text2, (WINDOW//2 - text2.get_width()//2, WINDOW//2 + 10))

    pg.display.flip()
    clock.tick(15)



