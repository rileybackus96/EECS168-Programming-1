import math

class Circle:
    def __init__(self):
        self.name = ''
        self.radius = 0.0
        self.x_cord = 0.0
        self.y_cord = 0.0

    def diameter(self):
        return self.radius * 2

    def area(self):
        return math.pi * (self.radius**2)

    def circumference(self):
        return 2 * math.pi * self.radius

    def distance_orgin(self):
        return math.sqrt((self.x_cord **2) + (self.y_cord **2))

    def distance_circle(self,other):
        return math.sqrt(((self.x_cord - other.x_cord) **2) + ((self.y_cord - other.y_cord) **2))

    def is_inside(self,other):
        if self.distance_circle(other) + self.radius <= other.radius or other.distance_circle(self) + other.radius <= self.radius:
            return True
        else:
            return False

    def is_intersect(self,other):
        if self.distance_circle(other) - self.radius - other.radius < 0 and not self.is_inside(other):
            return True
        else:
            return False

    def is_overlap(self,other):
        if self.x_cord == other.x_cord and self.y_cord == other.y_cord and self.radius == other.radius:
            return True
        else:
            return False
            
    def __str__(self):
        output = 'The radius is: '
        output = output + str(self.radius)
        return output

    def __gt__(self, other):
        if self > other:
            return True
        else:
            return False
