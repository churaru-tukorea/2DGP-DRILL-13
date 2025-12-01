import random

from pico2d import *
import game_framework


import game_world
import common

from boy import Boy
from court import Court
from ball import Ball


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()

        else:
            common.boy.handle_event(event)


def init():
    common.court = Court()
    game_world.add_object(common.court, 0)

    common.boy = Boy()
    game_world.add_object(common.boy, 1)

    #공 100개를 생성하고 common.court 안 속 랜덤한 위치에 넣을거. 이때 balls를 common에 있는 그걸로 게임월드에 넣으면?
    #list comprehension으로 공 100개 생성
    common.balls = [Ball(random.randint(25, common.court.w - 25), random.randint(25, common.court.h - 25))
                    for _ in range(100)]
    game_world.add_objects(common.balls, 1)

    game_world.add_collision_pair('boy:ball', common.boy, None)
    for ball in common.balls:
        game_world.add_collision_pair('boy:ball', None, ball)



def finish():
    game_world.clear()
    pass


def update():
    game_world.update()
    game_world.handle_collisions()

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def pause():
    pass

def resume():
    pass

