from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('run_animation.png')

frame = 0
for x in range(0, 800, 10):
    clear_canvas() # 후면 버퍼 내용 제거
    grass.draw(400, 30)
    character.clip_draw(frame * 100, 0, 100, 100, x, 90, 200, 200) # clip_draw를 통해 스프라이트 시트 이미지에서 좌하단 좌표, 폭과 높이, 해당 부분의 그림을 그릴 좌표
    # 맨 마지막 인자로 사이즈를 주면 크기 조절도 가능하다.
    # clip_composite_draw를 통해 회전이나 좌우 반전도 가능하다. 좌우 반전은 'h'를 인자로 주면 된다.
    update_canvas()
    frame = (frame + 1) % 8
    delay(0.05)


close_canvas()

