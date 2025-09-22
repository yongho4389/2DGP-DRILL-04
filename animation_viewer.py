from pico2d import *

open_canvas()

character = load_image('sprites_sheets.png') # 스프라이트 시트 추가

# 기능 구현 부분
def walk():
    frame = 0
    for i in range(6):
        clear_canvas()
        character.clip_draw(frame * 100, 409, 95, 95, 400, 300, 300, 300)
        frame += 1
        update_canvas()
        delay(0.1)
    pass


def fight_ready():
    frame = 0
    for i in range(8):
        clear_canvas()
        character.clip_draw(frame * 100, 505, 95, 95, 400, 300, 300, 300)
        frame += 1
        update_canvas()
        delay(0.1)
    pass


def punch():
    frame = 0
    for i in range(4):
        clear_canvas()
        character.clip_draw(frame * 100, 119, 95, 95, 400, 300, 300, 300)
        frame += 1
        update_canvas()
        delay(0.1)
    pass


def die():
    frame = 0
    for i in range(4):
        clear_canvas()
        character.clip_draw(frame * 100, 20, 95, 95, 400, 300, 300, 300)
        frame += 1
        update_canvas()
        delay(0.1)
    pass


while True:
    for i in range(5):
        walk()
    delay(1)
    for i in range(5):
        fight_ready()
    delay(1)
    for i in range(5):
        punch()
    delay(1)
    for i in range(5):
        die()
    delay(1)
    #pass

close_canvas()