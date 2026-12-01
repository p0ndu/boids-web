#!venv/bin/python3

# setup.py
# init file

from boid import Boid
from predator import Predator
from flock import Flock

import numpy as np



# places boids and preds in random position facing random direction
# adds to flock
# returns flock
def setup(res, num_boids, boid_conf, num_preds, pred_conf):
    flock= Flock()
    counter = 0

    boid_data = _make_boids(res, num_boids, boid_conf["max_speed"])
    pred_data = _make_preds(res, num_preds, pred_conf["max_speed"])

    all_data = boid_data + pred_data
    for a in all_data:
        # if its a boid
        if a[2] == True:
            a = Boid(counter, 
                                a[0],
                                a[1],
                                boid_conf)
            flock.add_boid(a)
        else:
            a = Predator(counter,
                                    a[0],
                                    a[1],
                                    pred_conf)
            flock.add_pred(a)
        counter += 1

    return flock


# decide random starting pos and dir for boids
# probably generalise to also handle preds later on
def _make_boids(res, num_boids, boid_speed):
    boids = []

    for i in range(num_boids):
        # position as a vector
        position = np.array([
            np.random.uniform(0, res[0]),
            np.random.uniform(0, res[1]),
        ])

        # random direction in radians, converted to a velocity vector
        dir = np.random.uniform(0, 2 * np.pi)
        velocity = boid_speed * np.array([np.cos(dir), np.sin(dir)])

        # true indicates its a boid
        boids.append((position, velocity, True))

    return boids

# same as above realy
def _make_preds(res, num_preds, pred_speed):
    preds = []
    
    for i in range(num_preds):
        position = np.array([
            np.random.uniform(0, res[0]),
            np.random.uniform(0, res[1]),
        ])

        dir = np.random.uniform(0, 2 * np.pi)
        velocity = pred_speed * np.array([np.cos(dir), np.sin(dir)])

        # false indicates its a pred
        preds.append((position, velocity, False))

    return preds

