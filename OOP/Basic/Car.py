class Car: ## declaring a class 
    def __init__(self,model,year,color,forSale) :## constructor - describing attributes of the class
        self.model = model
        self.year = year
        self.color = color
        self.forSale = forSale

 ## describing every functions of the class
    def display(self): ## method to display the car details
        print(f"Model :{self.model},Year :{self.year},Color :{self.color}")
        print(f"For Sale :{self.forSale}")  

    def isDriving(self):
        print(f"{self.model} is driving")
    def isStopping(self):
            print(f"{self.model} is stopping")