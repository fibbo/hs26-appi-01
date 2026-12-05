import math


class Vector:
    def __init__(self, *components):
        self.components = list(components)

    def __str__(self):
        return f"Vector({', '.join(str(c) for c in self.components)})"

    @property
    def x(self):
        return self.components[0]

    @property
    def y(self):
        return self.components[1]

    @property
    def z(self):
        return self.components[2]

    def dot(self, other):
        return sum(
            a * b for a, b in zip(self.components, other.components, strict=True)
        )

    def norm(self):
        return math.sqrt(self.dot(self))

    def normalize(self):
        return self / self.norm()

    def cross(self, other):
        return Vector(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )

    def __add__(self, other):
        return Vector(
            *(a + b for a, b in zip(self.components, other.components, strict=True))
        )

    def __sub__(self, other):
        return self + -other

    def __mul__(self, scalar):
        return Vector(*(c * scalar for c in self.components))

    def __rmul__(self, scalar):
        return self * scalar

    def __truediv__(self, scalar):
        return self * (1 / scalar)

    def __neg__(self):
        return Vector(*(-c for c in self.components))

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.components == other.components

    def __getitem__(self, index):
        return self.components[index]
