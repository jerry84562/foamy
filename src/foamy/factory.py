"""Create the starting points for the foam agents (no Rhino needed)."""

import random
from math import dist

from foamy.params import SPACING


def box_points(size, spacing=SPACING, seed=1, tries=30):
    """Evenly spread random points in a cube centred on the origin.

    size, spacing: mm. Returns a list of (x, y, z).
    """
    rng = random.Random(seed)  # same seed = same points
    count = max(1, round(size**3 / spacing**3))
    half = size / 2

    points = []
    for _ in range(count):
        # Try several random spots and keep the one farthest from other points.
        candidates = [
            tuple(rng.uniform(-half, half) for _ in range(3)) for _ in range(tries)
        ]
        best = max(
            candidates,
            key=lambda c: min((dist(c, p) for p in points), default=0.0),
        )
        points.append(best)
    return points
