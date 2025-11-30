class PositionSmoother:
    def __init__(self, alpha=0.5):
        self.alpha = alpha
        self.prev = None

    def update(self, point):
        if point is None:
            return self.prev
        if self.prev is None:
            self.prev = point
            return point
        x = int(self.alpha * point[0] + (1 - self.alpha) * self.prev[0])
        y = int(self.alpha * point[1] + (1 - self.alpha) * self.prev[1])
        self.prev = (x, y)
        return self.prev
