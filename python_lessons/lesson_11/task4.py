class Punkt:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"({self.x}, {self.y})"


# Tworzenie obiektów klasy Punkt
punkt1 = Punkt(2, 6)
punkt2 = Punkt(-3, 5)
punkt3 = Punkt(0, 0)

# Wydrukowanie punktów
print(punkt1)
print(punkt2)
print(punkt3)
