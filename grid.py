#!/venv/bin/python3

# grid.py
# Spatial Hash Grid implementation
# to avoid O(n^2) time complexity to calculate neighbouring boids

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from boid import Boid


class Grid:
    def __init__(self, flock, res, vision_range) -> None:
        self.num_cells_across: int = math.floor(res[0] / vision_range)
        self.cell_size: float = res[0] / self.num_cells_across

        self._build_grid()

        for entity in flock.boids + flock.preds:
            self._insert_boid(entity)


    def rebuild_grid(self, flock) -> None:
        self._build_grid()

        for entity in flock.boids + flock.preds:
            self._insert_boid(entity)


    def get_potential_neighbours(self, boid):
        boid_coords = self._find_cell(boid)

        to_check = self._get_cells_to_check(boid_coords)
        neighbours = []

        for c in to_check:
            neighbours.extend(self._get_boids_in_cell(c))

        return neighbours


#===================================================================
    # internal helper funcs

    def _build_grid(self) -> None:
        self.grid: list[list[list[Any]]] = [
            [[] for _ in range(self.num_cells_across)]
            for _ in range(self.num_cells_across)
        ]


    def _find_cell(self, boid) -> tuple[int, int]:
        x, y = boid.pos

        cx = math.floor( x / self.cell_size)
        cy = math.floor( y / self.cell_size)

        return cx, cy

        

    def _insert_boid(self, boid) -> None:
        cx: int = math.floor(boid.pos[0] / self.cell_size) 
        cy: int = math.floor(boid.pos[1] / self.cell_size) 

        self.grid[cx][cy].append(boid)


    def _get_cells_to_check(self, centre) -> list[tuple[int, int]]:
        x, y = centre
        ub: int = self.num_cells_across
        to_check: list[tuple[int, int]] = []

        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                cx, cy = x + dx, y + dy

                if 0 <= cx < ub and 0 <= cy < ub:
                    to_check.append((cx, cy))

        return to_check


    def _get_boids_in_cell(self, coord) -> list[Boid]:
        boids: list[int] = self.grid[coord[0]][coord[1]]

        return boids
