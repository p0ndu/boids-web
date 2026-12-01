#!/venv/bin/python3

# main.py
# entry point and main loop

from __future__ import annotations

import asyncio
import json

import pygame

import sim
from flock import Flock
from grid import Grid
from init_flock import setup

try:
    from js import CONFIG  # set by index.html when running in the browser
except ImportError:
    CONFIG = None


def _load_config():
    with open('config.json') as f:
        return json.load(f)


# push the values chosen with the browser sliders onto the live agents
def _apply_live_config(fl: Flock) -> None:
    if CONFIG is None:
        return

    av = float(CONFIG.avoidance_w)
    al = float(CONFIG.alignment_w)
    co = float(CONFIG.cohesion_w)
    fe = float(CONFIG.fear_w)
    ms = float(CONFIG.max_speed)
    hu = float(CONFIG.hunting_w)

    for b in fl.boids:
        b.avoidance_w = av
        b.alignment_w = al
        b.cohesion_w = co
        b.fear_w = fe
        b.max_speed = ms

    for p in fl.preds:
        p.hunting_w = hu


async def main():
    # setup
    pygame.init()

    # load config and initialise flock and grid
    temp = _load_config()
    gen_conf = temp["general"]
    boid_conf = temp["boid"]
    pred_conf = temp["predator"]

    res: tuple[int, int] = (gen_conf["width"], gen_conf["height"])
    fl: Flock = setup(res,
                      gen_conf["num_boids"],
                      boid_conf,
                      gen_conf["num_preds"],
                      pred_conf)

    gr: Grid = Grid(fl, res, boid_conf["vision_r"])
    screen = pygame.display.set_mode(res)

    # start it up
    running = True
    last_ms = pygame.time.get_ticks()
    while running:
        _apply_live_config(fl)

        # frame delta, capped so a backgrounded tab doesn't fling the flock
        now = pygame.time.get_ticks()
        dt = min((now - last_ms) / 1000, 0.05)
        last_ms = now

        gr, fl, running = sim.run_turn(screen, gr, fl, dt, res)
        await asyncio.sleep(1 / 120)  # yield to the browser each frame

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
