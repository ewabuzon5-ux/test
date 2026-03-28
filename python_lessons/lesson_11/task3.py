class Pracownik:
    def __init__(self, imie, stawka_godzinowa):
        self.imie = imie
        self.stawka_godzinowa = stawka_godzinowa
    
    def oblicz_pensje(self, liczba_godzin):
        return self.stawka_godzinowa * liczba_godzin


class Programista(Pracownik):
    def __init__(self, imie, stawka_godzinowa, jezyki_programowania):
        super().__init__(imie, stawka_godzinowa)
        self.jezyki_programowania = jezyki_programowania


# Tworzenie obiektu klasy Programista
programista1 = Programista("Ewa", 90, ["Python", "JavaScript", "Java"])

# Wywołanie metody oblicz_pensje
pensja = programista1.oblicz_pensje(120)

# Wydrukowanie wyników
print(f"Pracownik: {programista1.imie}")
print(f"Języki programowania: {', '.join(programista1.jezyki_programowania)}")
print(f"Pensja za 120 godzin: {pensja} zł")
