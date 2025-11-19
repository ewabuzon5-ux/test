class Film:
    def __init__(self, title, director, production_year):
        self.title = title
        self.director = director
        self.production_year = production_year
    
    def info(self):
        return f'"{self.title}" ({self.production_year}), directed by: {self.director}'


# Create three Film objects
film1 = Film("The Pianist", "Roman Polański", 2002)
film2 = Film("Gladiator", "Ridley Scott", 2000)
film3 = Film("The English Patient", "Anthony Minghella", 1996)

# Print information about films
print(film1.info())
print(film2.info())
print(film3.info())