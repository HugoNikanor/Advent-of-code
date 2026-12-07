class V2:
    x: float
    y: float

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other):
        return V2(self.x + other.x, self.y + other.y)

    def __mul__(self, other):
        return V2(self.x * other, self.y * other)

    def __truediv__(self, other):
        return self * (1/other)

    def __neg__(self):
        return V2(-self.x, -self.y)

    def __repr__(self):
        return f'V2({self.x}, {self.y})'
