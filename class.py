class Vehicle:
    pass
class Car(Vehicle):
    pass
class Plant:
    pass

my_car = Car()
my_number = 42

print(isinstance(my_car, Car))
print(isinstance(my_car, Vehicle))
print(isinstance(my_number, int))
print(isinstance(my_number, str))

#print(issubclass(Car, Vehicle))
#print(issubclass(Vehicle, Car))
#print(issubclass(Car, Plant))
#print(issubclass(Car, Car))
