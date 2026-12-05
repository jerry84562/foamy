
# The exposure algorithm test ONLY 6 faces, it needs to be rewrite in the future
VIEWS = [
    (1, 0, 0), (-1, 0, 0),   # right, left
    (0, 1, 0), (0, -1, 0),   # front, back
    (0, 0, 1), (0, 0, -1),   # up, down
]

# -------------------
# Evaporation
# -------------------
def exposure(directions):
    """Fraction of the 6 views that are open. 0 = covered, 1 = fully exposed.

    directions: unit vectors (x, y, z) pointing to each neighbor.
    """
    open_count = 0
    for v in VIEWS:
        blocked = False
        for d in directions:
            closeness = v[0] * d[0] + v[1] * d[1] + v[2] * d[2]
            if closeness > 0.8:  # within about 37 degrees of this view
                blocked = True
        if not blocked:
            open_count += 1
    return open_count / 6

def evaporate(g_water, exposure, evap_rate, dt):
    loss = evap_rate * exposure * dt
    return min(g_water, loss)


# ------------------------
# Diffusion
# ------------------------
def flow_factor(wetness, skin_wetness, skin_factor):
    pass

def diffuse(g_water, neighbor_waters, diff_rate, dt):
    change = 0.0
    for nb_water in neighbor_waters:
        change += diff_rate * (nb_water - g_water) * dt
    return change


# -------------------
# Shrinkage
# -------------------
def target_length(length_0, wetness, shrink_max):
    dryness = 1 - wetness
    shrink = dryness * shrink_max
    return length_0 * (1 - shrink)

def shrink_step(length, target, step_ratio):
    return (length - target) / 2 * step_ratio


# -----------------
# Gravity Sagging
# -----------------
def sag_step(water, solid, mass_0, gravity_step):
    mass = water + solid
    return gravity_step * mass / mass_0  # Less sagging as the agent is drier (lighter)