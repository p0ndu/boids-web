#!/venv/bin/python3

# agent.py
# shared agent state and steering behaviour

from abc import ABC, abstractmethod

import numpy as np

from utils import clamp

# just to avoid a huge number in the config
VELOCITY_SCALING_FACTOR = 50


class Agent(ABC):
    is_predator = False

    def __init__(self, id, pos, vel, conf):
        self.id = id
        self.pos = pos
        self.vel = vel

        self.size = conf["size"]
        self.colour = conf["colour"]
        self.max_speed = conf["max_speed"]
        self.max_turning_force = conf["max_turning_force"]
        self.vision_r = conf["vision_r"]

    def steer(self, others, dt) -> None:
        # get nearby entities
        self._refresh_relevant(others)

        # calculate where the agent wants to go
        total_force = self._calc_total_force()

        # if it wants to turn
        if np.linalg.norm(total_force) > 0:
            # where it wants to go, clamped to max speed
            desired = clamp(total_force, self.max_speed)
        else:
            # just continue in a straight line
            desired = self.vel

        # difference between where it wants to go and is currently headed
        # clamped to how fast its allowed to turn
        steering = clamp(desired - self.vel, self.max_turning_force)
        velocity = self.vel + (steering * dt * VELOCITY_SCALING_FACTOR)

        self.vel = clamp(velocity * self.max_speed, self.max_speed)

    # placeholder
    @abstractmethod
    def _refresh_relevant(self, others) -> None:
        pass

    # placeholder
    @abstractmethod
    def _calc_total_force(self):
        pass
