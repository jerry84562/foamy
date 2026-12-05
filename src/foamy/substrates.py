

class Substrate:
    def __init__(self, name, geometry, friction=0.8):
        self.name = name
        self.geometry = geometry
        self.friction = friction  # 0 = slippery, 1 = sticky, assumption

    def closest_point(self, point):
        return self.geometry.ClosestPoint(point)        

    def normal(self, point):
        closest = self.closest_point(point)