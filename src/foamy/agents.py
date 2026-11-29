from .gh_bridge import to_net_list, to_net_data
from .params import WATER_0, SOLID
import Rhino.Geometry as rg

from ABxM.Core.Agent import CartesianAgent  # type: ignore
from ABxM.Core.Behavior import BehaviorBase  # type: ignore


class FoamAgent(CartesianAgent):
    """A region composed of water, cellulose * other materials (solid), and air."""
    def __init__(self, position: rg.Point3d, behaviors: list = None):
        custom_data = to_net_data({
            "water": WATER_0,  # g
            "solid": SOLID,  # g
            "exposure": 0.0,  # 0-1
            "neighbors": [],
        })
        super().__init__(position, to_net_list(behaviors or [], BehaviorBase), custom_data)