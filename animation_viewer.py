from pico2d import *

open_canvas()

character = load_image('sprites_sheets.png') # 스프라이트 시트 추가

# 기능 구현 부분
def walk():
    clear_canvas()
    character.clip_draw(0, 400, 100, 100, 400, 300)
    update_canvas()

    pass


def fight_ready():
    pass


def punch():
    pass


def die():
    pass


while True:
    walk()
    #fight_ready()
    #punch()
    #die()
    #pass

close_canvas()