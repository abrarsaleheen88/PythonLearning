from Car import Car  ##importing the class Car from Car.py file

##creating objects
car1 = Car("Toyota", 2020, "Red", True)
car2 = Car("Honda", 2019, "Blue", False)
car3 = Car("Ford", 2021, "Black", True)

##printing 
print(car1.model)
print(car2.year)
print(car3.color)

car1.display()
car2.display()
car3.display()

car1.isDriving()
car2.isDriving()
car3.isStopping()
