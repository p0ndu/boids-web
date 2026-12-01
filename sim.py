#!/venv/bin/python3

# Handles sim logic

import math
import pygame
import boid
import flock
import grid

def run_turn(screen, grid, flock, dt, res):
    running = True
    keys = pygame.key.get_pressed()

    # shut down keybind
    if keys[pygame.K_q]:
        running = False

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running  = False


    # rebuild grid
    grid.rebuild_grid(flock)

    # calculate steering for each entity
    flock.steer(grid, dt)

    # moves boids and updates their positions
    flock.move_flock(dt, res)

    # update screen
    _render(screen, flock.boids, flock.preds)

    return grid, flock, running


def _render(screen, boids, preds):
    # fill screen with solid colour to wipe previous frame
    screen.fill("gray")

    # print boids
    for b in boids:
        _draw_arrow(screen, b.pos, b.vel, b.size, b.colour)

    # print preds
    for p in preds:
        _draw_arrow(screen, p.pos, p.vel, p.size, p.colour)

    # push to screen
    pygame.display.flip()


# claude section, i dont care that much about drawing the models
def _draw_arrow(screen, pos, velocity, size, color):
    direction = math.atan2(velocity[1], velocity[0])

    tip = (pos[0] + math.cos(direction) * size,
           pos[1] + math.sin(direction) * size)

    left = (pos[0] + math.cos(direction + 2.44) * size * 0.6,
            pos[1] + math.sin(direction + 2.44) * size * 0.6)
    right = (pos[0] + math.cos(direction - 2.44) * size * 0.6,
             pos[1] + math.sin(direction - 2.44) * size * 0.6)

    pygame.draw.polygon(screen, color, [tip, left, right])


