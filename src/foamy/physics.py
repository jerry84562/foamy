VIEWS = [
    (1, 0, 0), (-1, 0, 0),   # right, left
    (0, 1, 0), (0, -1, 0),   # front, back
    (0, 0, 1), (0, 0, -1),   # up, down
]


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
