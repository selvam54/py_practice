# class and object


class vehicle:
    def __init__(self,company,model):
        self.company=company
        self.model=model
        
    def normalcar(self):
        print("normal people car")
        
    def moving(self):
        print("cars moving")
        
    def get_company_model(self):
        print(f"i am a {self.company} {self.model}")
        
my_car=vehicle("tesla","xy")
my_car.get_company_model()
my_car.moving()

your_car=vehicle("mahandra","200")
your_car.get_company_model()
my_car.moving()

#inheritance

class airplane(vehicle):
    def __init__(self, company, model,size):
        super().__init__(company, model)
        self.size=size
        
    def brandambaster(self):
        print("csk")
        
    def moving(self):
        print("flying")
        
    def get_company_model(self):
        print(f"i am a {self.company} {self.model} {self.size}")
        
plane1=airplane("kingfisher","011","large")
plane1.get_company_model()
plane1.moving()
plane1.brandambaster()
plane1.normalcar()


        
#polimorphism

for i in (my_car,your_car,plane1):
    i.get_company_model()
    i.moving()
    
