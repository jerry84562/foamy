from foamy.params import SEARCH_DISTANCE, EVAP_RATE, DT
from foamy.physics import exposure, evaporate

from ABxM.Core.Behavior import BehaviorBase  # type: ignore



class EvaporationBehavior(BehaviorBase):
    def __init__(self, evap_rate=EVAP_RATE, dt=DT, search_distance=SEARCH_DISTANCE):
        super().__init__()
        self.evap_rate = evap_rate
        self.dt = dt
        self.search_distance = search_distance

    def find_neighbors(self, agent):
        return agent.AgentSystem.FindNeighbors(agent, self.search_distance)

    def find_directions(self, agent, neighbors):
        directions = []
        for nb in neighbors:
            v = nb.Position - agent.Position
            v.Unitize()
            directions.append((v.X, v.Y, v.Z))
        return directions

    def Execute(self, agent):
        neighbors = self.find_neighbors(agent)
        agent.NewCustomData["neighbors"] = neighbors

        exp = exposure(self.find_directions(agent, neighbors))

        water = agent.NewCustomData["water"]
        loss = evaporate(water, exp, self.evap_rate, self.dt)

        agent.NewCustomData["water"] = water - loss
        agent.NewCustomData["exposure"] = exp
