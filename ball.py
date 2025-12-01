from pico2d import *
import game_world
import game_framework
import common

PIXEL_PER_METER = (1.0 / 0.03)  # 1pixel = 3cm, 1m = 33.33 pixel
GRAVITY = 9.8  # 중력 가속도 (m/s²)

class Ball:
    image = None

    def __init__(self, x = 400, y = 300):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y

    def draw(self):
        # court의 물리 좌표계에 배치되지만 스크롤링 안에 들어왔을 때만 그리는게 맞는듯?
        # 그럴려면 공 그리기도 sx와 sy로 해서 그려놓으면 되나?
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        # 안그리는게 아니라 이게 화면 밖에서도 이게 충돌이나 상호작용이 있는 경우도 있으니까 그냥 그리는게 맞다 보통의 경우에는

        self.image.draw(sx, sy)

    def update(self):
        pass

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            game_world.remove_object(self)
