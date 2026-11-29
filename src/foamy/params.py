

# ------------------------------
# Constants
# ------------------------------
SPACING: float = 4.0  # mm
WET_DENSITY: float = 0.0005  # g/mm^3, assumption
WATER_FRACTION: float = 0.93  # 0-100%
EVAP_RATE: float = 5e-6  # g/s, unmeasured
DT: float = 60.0  # second


# ------------------------------
# Calculations
# ------------------------------
AGENT_MASS: float = WET_DENSITY * SPACING**3  # g
WATER_0: float = AGENT_MASS * WATER_FRACTION  # g, initial water
SOLID: float = AGENT_MASS * (1 - WATER_FRACTION)  # g
SEARCH_DISTANCE: float = 2.0 * SPACING  # mm