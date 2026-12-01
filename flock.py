#!/venv/bin/python3

# flock.py
# handles groups of boids

import grid
from predator import Predator

import numpy as np


class Flock:
    def __init__(self):
        self.boids: list[Boid] = []
        self.preds: list[Predator] = []

    def add_boid(self, to_add):
        self.boids.append(to_add)

    def add_pred(self, to_add):
        self.preds.append(to_add)

    # moves all entities in flock to their next position based on direction theyre facing
    def move_flock(self, dt, res):
        all_entities = self.boids + self.preds

        for b in all_entities:
            x, y = b.pos
            vx, vy = b.vel

            x = (x + vx * dt) % res[0]
            y = (y + vy * dt) % res[1]

            b.pos = (x, y)

    # calculates steering force for all entities in flock and updates their headings
    def steer(self, grid: grid.Grid, dt):
        self._resolve_caught_boids()

        for entity in self.boids + self.preds:
            others = grid.get_potential_neighbours(entity)
            entity.steer(others, dt)

    # kill boids that were caught
    def _resolve_caught_boids(self) -> None:
        # WIPE TO IT DOESNT DUPLICATE
        # god this bug took me a while to find
        caught: list[Boid] = []

        for p in self.preds:
            caught += p.caught
            p.caught = []

        if len(caught) != 0:
            self.boids = [b for b in self.boids if b not in caught]
