class Produkt:
    def __init__(self, nazwa, cena, kategoria):
        self.nazwa = nazwa
        self.cena = cena
        self.kategoria = kategoria


# Tworzenie obiektu klasy Produkt
produkt1 = Produkt("Suknia", 250, "Ubrania")

# Wydrukowanie każdego atrybutu w osobnej linii
print(produkt1.nazwa)
print(produkt1.cena)
print(produkt1.kategoria)
