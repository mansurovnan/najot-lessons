class animals:
    def __init__(self, age):
        self.age = age

class creature(animals):
    def __init__(self, breath,age):
        super().__init__(age)
        self.breath = breath

class cats(animals, creature):
    def __init__(self, colour, name, age, breath):
        
        
        creature.__init__(self,breath, age)
        self.colour = colour
        self.name = name
        

    def info(self):
        print(f"name: {self.name}")
        print(f"colour: {self.colour}")
        print(f"age: {self.age}")
        print(f"breath: {self.breath}")
            
            



cat = cats("black", "kitty", 15, True)


cat.info()

