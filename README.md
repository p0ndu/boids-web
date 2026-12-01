# Note: This file and the web conversion was handled by AI. I wanted to learn swarm algorithms and flocking behaviour, not too bothered about setting up a website or documentation

# Boids

Swarm simulation practice project. Boids use separation, alignment and cohesion
forces to flock, while predators chase and catch them.

This directory is a self-contained copy of the simulation with shared agent
logic extracted into `agent.py`. The original version is left untouched in the
parent directory.

## Play in browser

The simulation also runs in the browser via [Pyodide](https://pyodide.org)
(CPython compiled to WebAssembly). `index.html` boots Pyodide, loads `pygame-ce`
and `numpy`, copies the `.py` files and `config.json` into the browser
filesystem, then calls `main.main()`. A few sliders update flocking weights live.

There is no build step; it is a static site. See [Hosting](#hosting).

## Running

Requires Python 3.14+ and the packages in `requirements.txt`.

```bash
python -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python main.py
```

If the virtual environment is already present, only the last command is needed.
Run from this directory so `config.json` is found.

## Controls

- `Q`: quit the simulation

## Configuration

`config.json` is split into `general`, `boid` and `predator` sections. Edit these
at will to see how it changes the emergent behaviour of the swarm.

| Key | Meaning |
| --- | --- |
| `width`, `height` | Window and simulation size in pixels |
| `num_boids`, `num_preds` | Number of boids and predators spawned at startup |
| `size` | Size of each agent in pixels |
| `colour` | Pygame colour used to draw the agent |
| `max_speed` | Speed the agent is normalised to |
| `max_turning_force` | Per-tick cap on how much velocity can change |
| `vision_r` | Sensing radius, also used as the spatial grid's target cell size |
| `avoidance_r`, `avoidance_w` | Radius and weight for steering away from close boids |
| `alignment_r`, `alignment_w` | Radius and weight for matching neighbour headings |
| `cohesion_r`, `cohesion_w` | Radius and weight for steering towards the local centre |
| `cohesion_tau` | Time constant converting the cohesion offset into px/s |
| `fear_r`, `fear_w` | Radius and weight for steering away from predators |
| `catch_radius` | Distance at which a predator catches a boid |
| `hunting_r`, `hunting_w` | Radius and weight for chasing the closest boid |
| `finding_w` | Weight for steering towards the local centre of the prey |

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Entry point and main loop |
| `init_flock.py` | Creates the initial flock from config |
| `sim.py` | Per-frame rendering, movement and grid rebuild |
| `flock.py` | Group-level agent operations |
| `grid.py` | Spatial hash grid and neighbour shortlisting |
| `agent.py` | Shared agent state and steering behaviour |
| `boid.py` | Boid-specific perception and forces |
| `predator.py` | Predator-specific perception, forces and catching |
| `utils.py` | Distance, clamp and neighbour-filtering helpers |
| `config.json` | Simulation settings |
| `index.html` | Static browser shell: Pyodide bootstrap and sliders |

## Design notes

`Agent` holds the fields common to boids and predators (`id`, `pos`, `vel`,
`size`, `colour`, `max_speed`, `max_turning_force`, `vision_r`) and owns the
whole steering pipeline in `steer(others, dt)`. Subclasses only implement
`_refresh_relevant(others)` and `_calc_total_force()`. The `is_predator` class
flag lets a boid split its grid neighbours into flockmates and predators
without circular imports; predators are inserted into the grid too, and filter
other predators out of their prey list.

## Hosting

The site is plain static files, so any static host works. For GitHub Pages:

1. Push this directory to a GitHub repository (default branch `main`).
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Pick branch `main` and folder `/ (root)`, then **Save**.
5. Open `https://<username>.github.io/<repo>/` once the first deploy finishes.

The empty `.nojekyll` file tells GitHub Pages to serve the files unchanged.
Test locally with a web server rather than opening the file directly:

```bash
python -m http.server 8000
# open http://localhost:8000
```

