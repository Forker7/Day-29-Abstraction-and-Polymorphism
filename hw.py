class bmw:

    def cost(self):
        print("Bwm is expense than ferrari")

    def mileage(self):
        print("milege is very low")

    def speed(self):
        print("Its highest speed is over 300 km/s")

class ferrari:

    def cost(self):
        print("Ferrai is cheap than Bwm")

    def mileage(self):
        print("milege is very high")

    def speed(self):
        print("Its highest speed is lower than 300 km/s")

obj_1 = bmw()
obj_2 = ferrari()

for i in (obj_1,obj_2):
    i.cost()
    i.mileage()
    i.speed()