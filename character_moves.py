from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

for x in range(0, 800, 5):
    clear_canvas()
    grass.draw(400, 30) # 후면 버퍼에 그림 그리기
    character.draw(x, 90) # 후면 버퍼에 그림 그리기
    update_canvas() # 후면 버퍼의 내용을 앞면 버퍼로 복사하여 실제 모니터에 출력 (페이지 플리핑)
    delay(0.01)

close_canvas()

