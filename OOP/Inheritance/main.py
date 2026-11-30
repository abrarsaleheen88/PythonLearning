##inheritance

class Animal:
    def __init__(self,name,isAlive):
     self.name=name
     self.isAlive=isAlive

    def eat(self):
       print(f"{self.name} is eating")

class Dog(Animal): ## inside the pranthesis the animal class is passed through inheritance  
   pass
   def bark(self):
         print(f"{self.name} is barking")

class Cat(Animal): ## inside the pranthesis the animal class is passed through inheritance  
   pass
   def meow(self):
         print(f"{self.name} is meowing")

class  mouse(Animal): ## inside the pranthesis the animal class is passed through inheritance  
   pass
   def squeek(self):
         print(f"{self.name} is squeeking")



dog = Dog("Buddy", True)
cat = Cat("Whiskers", True)
Mouse = mouse("Jerry", True)

print(dog.name)
print(cat.isAlive)
print(Mouse.name)

dog.eat()
cat.eat()
Mouse.eat()

dog.bark()
cat.meow()
Mouse.squeek()




