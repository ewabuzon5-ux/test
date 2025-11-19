class User:
    def __init__(self, age: int):
        self._age = 0  
        self.age = age  
    
    @property
    def age(self) -> int:
        """Getter - zwraca wiek użytkownika"""
        return self._age
    
    @age.setter
    def age(self, value: int) -> None:
        """Setter - waliduje i ustawia wiek"""
        if 0 <= value <= 120:
            self._age = value
        else:
            print(f"Error: Age must be between 0 and 120. Provided value: {value}")


user1 = User(57)
print(f"User age: {user1.age}")

user1.age = 30
print(f"User age after update: {user1.age}")

user1.age = 210

user1.age = -8

print(f"Final user age: {user1.age}")

user2 = User(200)  
print(f"User2 age: {user2.age}")