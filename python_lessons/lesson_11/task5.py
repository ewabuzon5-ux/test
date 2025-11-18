class Figura:
    def oblicz_pole(self):
        pass


class Kwadrat(Figura):
    def __init__(self, bok):
        self.bok = bok
    
    def oblicz_pole(self):
        return self.bok ** 2


class Kolo(Figura):
    def __init__(self, promien):
        self.promien = promien
    
    def oblicz_pole(self):
        PI = 3.14159
        return PI * self.promien ** 2


# Tworzenie obiektów
kwadrat1 = Kwadrat(5)
kolo1 = Kolo(3)

# Lista zawierająca figury
figury = [kwadrat1, kolo1]

# Wydrukowanie pola każdej figury w pętli
for figura in figury:
    pole = figura.oblicz_pole()
    print(f"Pole figury {figura.__class__.__name__}: {pole}")