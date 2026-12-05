

# ------------------------------
# Constants
# ------------------------------
SPACING: float = 4.0  # mm
WET_DENSITY: float = 0.0005  # g/mm^3, assumption
WATER_FRACTION: float = 0.93  # 0-100%
EVAP_RATE: float = 5e-6  # g/s, unmeasured
DT: float = 60.0  # second

DIFF_RATE: float = 3e-5  # 1/s, assumption

SHRINK_MAX: float = 0.5  # 0-100%, shrink 50% when 100% dry, from Jim
STEP_RATIO: float = 0.5  # 0-100%, assumption

ATTACH_DISTANCE: float = 3.0  # mm, assumption

HARDEN_WETNESS: float = 0.05  # 0-100%, assumption
DRY_MOBILITY: float = 0.1  # 0-1, assumption

GRAVITY_STEP: float = 0.01  # mm/step, load parameter, calibrate with photos?, assumption

# ------------------------------
# Calculations
# ------------------------------
AGENT_MASS: float = WET_DENSITY * SPACING**3  # g
WATER_0: float = AGENT_MASS * WATER_FRACTION  # g, initial water
SOLID: float = AGENT_MASS * (1 - WATER_FRACTION)  # g
SEARCH_DISTANCE: float = 2.0 * SPACING  # mm

DIFF_DISTANCE: float = 1.5 * SPACING  # mm

BOND_DISTANCE: float = 1.5 * SPACING  # mm