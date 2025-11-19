from dataclasses import dataclass

@dataclass
class Film:
    title: str
    director: str
    production_year: int

film1 = Film("Titanic", "James Cameron", 1997)
film2 = Film("Pretty Woman", "Garry Marshall", 1990)

print(film1)
print(film2)