#çember örneği

class Circle():
    def __init__(self,radius):
        """Initializes self with radius"""
        self.radius = radius

    def get_radius(self):
        """Returns the radius of self"""
        return self.radius

    def set_radius(self,radius):
        """radius is a number
        changes the radius of self to radius"""
        self.radius = radius

    def get_area(self):
        """returns the area of self using pi=3.14"""
        return 3.14 * self.radius ** 2

    def equal(self,c):
        """"c is a circle object 
        returns true if self and c have the same radius value"""
        return self.radius == c.get_radius()

    def bigger (self,c):
        """c is a circle object
        returns self or c , the circle object with the bigger radius"""
        if self.radius >= c.get_radius():
            return self
        else:
            return c