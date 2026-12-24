from dataclasses import dataclass

# Without dataclass
class User:
    name: str
    age: int
    email: str

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def __repr__(self):
        return f"User(name={self.name!r}, age={self.age}, self={self.email!r})"

    def __eq__(self, value):
         if not isinstance(value, User):
             return NotImplemented
         
         return ( self.name == value.name and self.age == value.age and self.email == value.email )


user1 = User("Kaushik", 22, "kaushverse7@gmail.com")
user2 = User("Kaushik", 22, "kaushverse7@gmail.com")

print(user1 == user2)

# With dataclass

@dataclass()
class Point:
    x: int
    y: int


p1 = Point(1, 2)
p2 = Point(1, 2)

print(p1)
print(p1 == p2)

# Example 2
@dataclass
class Product:
    name: str
    price: float
    quantity: int

    def total(self) -> float:
        return self.price * self.quantity


product = Product("Laptop", 75000, 2)

print(product)
print("Total:", product.total())

        