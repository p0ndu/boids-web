#!/venv/bin/python3

# utils.py
# helper funcs

import numpy as np

# a and b should be boids or predators
# returns offset vector and distance magnitude
def calc_distance(a, b):
    # vector distance
    offset = np.array(a.pos) - np.array(b.pos)
    d = np.linalg.norm(offset)

    return offset, d

# clamps vector to a max magnitude while keeping direction
def clamp(vec, max_len):
    magnitude = np.linalg.norm(vec)

    if magnitude > max_len:
        return (vec / magnitude) * max_len
    else:
        return vec

# returns list of objects containing ref to obj, offset and distance magnitude
def get_relevant_boids(source, others):
    relevent: list[Boid] = []

    for a in others:
        offset, d = calc_distance(source, a)

        # prune to relevant only
        if d <= source.vision_r:
            neighbour_obj = {
                "boid": a,
                "offset": offset,
                "distance": d
            }

            relevent.append(neighbour_obj)

    return relevent


