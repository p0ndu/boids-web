#!/venv/bin/python3

# predator.py
# predator class

import numpy as np

from agent import Agent
from utils import get_relevant_boids


class Predator(Agent):
    is_predator = True

    def __init__(self, id, pos, vel, conf):
        super().__init__(id, pos, vel, conf)

        self.catch_radius = conf["catch_radius"]
        # using vision_r from base class instead of dedicated finding_r
        # maybe change this later as vision_r doesnt really do anything else I dont think?
        self.finding_w = conf["finding_w"]
        self.hunting_r = conf["hunting_r"]
        self.hunting_w = conf["hunting_w"]

        # boids to chase
        self.prey = []
        # boids to kill on next game loop
        self.caught = []

    # refresh prey list
    def _refresh_relevant(self, others) -> None:
        boids = [b for b in others if not b.is_predator]
        self.prey = get_relevant_boids(self, boids)

    # calculate forces, multiply by weight and sum
    def _calc_total_force(self):
        fi_f = self._calc_finding_force()
        hu_f = self._calc_hunting_force()

        return fi_f * self.finding_w + hu_f * self.hunting_w

    # force that directs pred towards average location of boids in range
    def _calc_finding_force(self):
        sum_offset = np.zeros(2)
        num_in_range = 0

        # sum the offset of all boids in range
        for p in self.prey:
            if 0 < p["distance"] < self.vision_r:
                sum_offset += p["offset"]
                num_in_range += 1

        # return inverse of the average offset
        if num_in_range == 0:
            return np.zeros(2)
        else:
            return -(sum_offset / num_in_range)

    # force that chases down closest boid
    def _calc_hunting_force(self):
        # big fat starting number
        closest_dist = 999999999
        closest_boid = None

        # get closest boid's offset and distance
        for p in self.prey:
            if p["distance"] <= self.catch_radius:
                self.caught.append(p["boid"])

            if (0 < p["distance"] <= self.hunting_r) and (p["distance"] < closest_dist):
                closest_dist = p["distance"]
                closest_boid = p["offset"]

        # steer towards closest boid found
        if closest_boid is not None:
            return -closest_boid
        else:
            return np.zeros(2)
