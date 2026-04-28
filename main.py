class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    

    def start(self):
        print(f'A car with {self.horsepower} HP is starting')
    
class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.horsepower = Engine(horsepower)

    def start(self):
        print(f'{self.brand} is Staring. it has {self.horsepower} HP')        
