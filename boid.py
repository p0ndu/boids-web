#!/venv/bin/python3

# boid.py
# boid class

import numpy as np

from agent import Agent
from utils import clamp, get_relevant_boids


class Boid(Agent):
    def __init__(self, id, pos, vel, conf):
        super().__init__(id, pos, vel, conf)

        # the radius that a force takes entities into account
        self.avoidance_r = conf["avoidance_r"]
        self.alignment_r = conf["alignment_r"]
        self.cohesion_r = conf["cohesion_r"]
        self.fear_r = conf["fear_r"]

        # how much that force contributes to steering
        self.avoidance_w = conf["avoidance_w"]
        self.alignment_w = conf["alignment_w"]
        self.cohesion_w = conf["cohesion_w"]
        self.fear_w = conf["fear_w"]

        # time factor to convert to px/s 
        # all forces being the same unit helps with reasoning about weights
        self.cohesion_tau = conf["cohesion_tau"]

        # shortlist of boids and preds within range of the forces
        self.relevant_boids = []
        self.relevant_preds = []

    # refresh relevant lists
    def _refresh_relevant(self, others) -> None:
        # split others
        boids = [b for b in others if not b.is_predator]
        preds = [p for p in others if p.is_predator]

        # update lists
        self.relevant_boids = get_relevant_boids(self, boids)
        self.relevant_preds = get_relevant_boids(self, preds)

    # calc forces, multiply by weights and sum
    def _calc_total_force(self):
        # force calculation
        av_f = self._calc_avoidance_force()
        al_f = self._calc_alignment_force()
        co_f = self._calc_cohesion_force()
        fe_f = self._calc_fear_force()

        # mult by weight and return
        return (av_f * self.avoidance_w + al_f * self.alignment_w
                + co_f * self.cohesion_w + fe_f * self.fear_w)

    # the force that stops boids stacking ontop of eachother
    def _calc_avoidance_force(self):
        resulting_force = np.zeros(2)

        for n in self.relevant_boids:
            # if boids is close enough to have effect
            if 0 < n["distance"] < self.avoidance_r:
                # strength is inversely proportional to distance
                # i.e steer more if youre about to run into another boid
                strength = (self.avoidance_r - n["distance"]) / self.avoidance_r
                # convert to unit vector and multiply by strength
                # then sum
                resulting_force += (n["offset"] / n["distance"]) * strength

        # clamp to max_speed
        # multiplying by speed returns value in px/s
        return clamp(resulting_force * self.max_speed, self.max_speed)

    # the force that keeps boids going in the same direction
    def _calc_alignment_force(self):
        sum_vel = np.zeros(2)
        num_neighbours = 0

        # sum velocities of all boids in range
        for n in self.relevant_boids:
            if 0 < n["distance"] < self.alignment_r:
                sum_vel += n["boid"].vel
                num_neighbours += 1

        # return average velocity
        if num_neighbours == 0:
            return np.zeros(2)
        else:
            return sum_vel / num_neighbours

    # the force that keeps boids flocking together
    def _calc_cohesion_force(self):
        sum_offset = np.zeros(2)
        num_neighbours = 0

        # sum the offset vector to all boids in range
        for n in self.relevant_boids:
            if 0 < n["distance"] < self.cohesion_r:
                sum_offset += n["offset"]
                num_neighbours += 1

        if num_neighbours == 0:
            return np.zeros(2)
        else:
            # centre_offset = inverse of average offset vector
            centre_offset = -(sum_offset / num_neighbours)
            # tau is a unit of time
            # converts to px/s like all other forces, and clamps to max_speed
            return clamp(centre_offset / self.cohesion_tau, self.max_speed)

    # the force applied by nearby preds
    def _calc_fear_force(self):
        resulting_force = np.zeros(2)

        for p in self.relevant_preds:
            # just to avoid div 0
            distance = max(p["distance"], 1e-6)

            # inverse square calculation
            # have boid be much more scared as pred gets closer
            if distance <= self.fear_r:
                resulting_force += (p["offset"] / distance) * ((self.fear_r / distance) ** 2)

        # multiply by speed to get to px/s
        return clamp(resulting_force * self.max_speed, self.max_speed)
