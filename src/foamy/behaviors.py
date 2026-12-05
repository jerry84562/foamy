from foamy.params import SEARCH_DISTANCE, EVAP_RATE, DT, WATER_0
from foamy.params import DIFF_RATE, DIFF_DISTANCE
from foamy.params import SHRINK_MAX, STEP_RATIO, BOND_DISTANCE, DRY_MOBILITY
from foamy.params import ATTACH_DISTANCE
from foamy.params import HARDEN_WETNESS
from foamy.params import AGENT_MASS, SOLID, GRAVITY_STEP

from foamy.physics import exposure, evaporate
from foamy.physics import diffuse
from foamy.physics import target_length, shrink_step
from foamy.physics import sag_step

from ABxM.Core.Behavior import BehaviorBase  # type: ignore
from Rhino.Geometry import Vector3d


# ---------------------------
# Helpers
# ---------------------------
def _find_neighbors(agent, distance):
    return agent.AgentSystem.FindNeighbors(agent, distance)


# ---------------------------
# Agent-to-Agent
# ---------------------------
class DiffusionBehavior(BehaviorBase):
    def __init__(self, diff_rate=DIFF_RATE, dt=DT, search_distance=DIFF_DISTANCE):
        super().__init__()
        self.diff_rate = diff_rate
        self.dt = dt
        self.search_distance = search_distance

    def Execute(self, agent):
        neighbors = _find_neighbors(agent, self.search_distance)

        water = agent.CustomData["water"]
        neighbor_waters = [nb.CustomData["water"] for nb in neighbors]

        change = diffuse(water, neighbor_waters, self.diff_rate, self.dt)
        agent.NewCustomData["water"] += change


class ShrinkageBehavior(BehaviorBase):
    def __init__(
        self,
        shrink_max=SHRINK_MAX,
        step_ratio=STEP_RATIO,
        bond_distance=BOND_DISTANCE,
        dry_mobility=DRY_MOBILITY
    ):
        super().__init__()
        self.shrink_max = shrink_max
        self.step_ratio = step_ratio
        self.bond_distance = bond_distance
        self.dry_mobility = dry_mobility

    def find_bonds(self, agent):
        neighbors = _find_neighbors(agent, self.bond_distance)

        bonds = {}
        for nb in neighbors:
            dist = (nb.Position - agent.Position).Length
            bonds[nb.Id] = dist
        return bonds
    
    def Execute(self, agent):
        bonds = agent.CustomData["bonds"]
        if not bonds:
            bonds = self.find_bonds(agent)
            agent.NewCustomData["bonds"] = bonds

        if agent.NewCustomData["is_attached"] or not bonds:
            return

        water = agent.CustomData["water"]
        total = Vector3d(0, 0, 0)

        for nb_id, length_0 in bonds.items():
            nb = agent.AgentSystem.Agents[nb_id]

            avg_water = (water + nb.CustomData["water"]) / 2
            wetness = avg_water / WATER_0  # 0: fully dry, 1: fully wet

            target_lng = target_length(length_0, wetness, self.shrink_max)  # Shorten Gradually

            dire = nb.Position - agent.Position
            step = shrink_step(dire.Length, target_lng, self.step_ratio)

            dire.Unitize()
            total += dire * step
        
        move = total / len(bonds)  # vector
        # Add gravity sagging
        move += Vector3d(0, 0, -1) * agent.NewCustomData["sag"]

        # If dried (hardened), the agent moves slower rather than stop moving
        mobility = self.dry_mobility if agent.NewCustomData["is_hardened"] else 1.0

        agent.AddMove(move * mobility)


# ---------------------------------
# Agent-to-Object
# ---------------------------------
class AttachmentBehavior(BehaviorBase):
    def __init__(self, substrate, attach_distance=ATTACH_DISTANCE):
        super().__init__()
        self.substrate = substrate
        self.attach_distance = attach_distance

    def Execute(self, agent):
        if agent.CustomData["is_attached"] is not None:
            return

        closest = self.substrate.closest_point(agent.Position)
        dire = closest - agent.Position
        is_attached = dire.Length <= self.attach_distance

        agent.NewCustomData["is_attached"] = is_attached

        if is_attached:
            dire.Unitize()
            agent.NewCustomData["attach_dire"] = (dire.X, dire.Y, dire.Z)


class ContactBehavior(BehaviorBase):  # Replace AttachmentBehavior
    def __init__(self, substrate, contact_distance):
        super().__init__()
        self.substrate = substrate
        self.contact_distance = contact_distance

    def Execute(self, agent):
        pass


class CollisionBehavior(BehaviorBase):
    # def __init__(self, collide_distance):
    #    super().__init__()
    # self.collide_distance = collide_distance
    pass

    def Execute(self, agent):
        pass


# ---------------------------------
# Agent-to-Environment
# ---------------------------------
class EvaporationBehavior(BehaviorBase):
    def __init__(self, evap_rate=EVAP_RATE, dt=DT, search_distance=SEARCH_DISTANCE):
        super().__init__()
        self.evap_rate = evap_rate
        self.dt = dt
        self.search_distance = search_distance

    def find_directions(self, agent, neighbors):
        directions = []
        for nb in neighbors:
            v = nb.Position - agent.Position
            v.Unitize()
            directions.append((v.X, v.Y, v.Z))
            
        attach_dire = agent.NewCustomData["attach_dire"]
        if attach_dire:
            directions.append(attach_dire)
        return directions

    def Execute(self, agent):
        neighbors = _find_neighbors(agent, self.search_distance)
        agent.NewCustomData["neighbors"] = neighbors

        exp = exposure(self.find_directions(agent, neighbors))

        water = agent.NewCustomData["water"]
        loss = evaporate(water, exp, self.evap_rate, self.dt)

        agent.NewCustomData["water"] = water - loss
        agent.NewCustomData["exposure"] = exp


class GravityBehavior(BehaviorBase):
    def __init__(self, gravity_step=GRAVITY_STEP):
        super().__init__()
        self.gravity_step = gravity_step

    def Execute(self, agent):
        if agent.NewCustomData["is_attached"]:
            return

        water = agent.NewCustomData["water"]
        sag = sag_step(water, SOLID, AGENT_MASS, self.gravity_step)
        agent.NewCustomData["sag"] = sag


# ---------------------------------
# Agent State-Changing
# ---------------------------------
class HardeningBehavior(BehaviorBase):
    def __init__(self, harden_wetness=HARDEN_WETNESS):
        super().__init__()
        self.harden_wetness = harden_wetness

    def Execute(self, agent):
        if agent.CustomData["is_hardened"]:
            return

        wetness = agent.NewCustomData["water"] / WATER_0  # wetness after evaporation, 0-1
        if wetness <= self.harden_wetness:
            agent.NewCustomData["is_hardened"] = True