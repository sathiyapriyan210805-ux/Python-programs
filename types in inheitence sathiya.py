class vehicle():
    def start(self):
        print("vehicle is stared")

class car(vehicle):
    def start(self):
        print("car is started")

v1=vehicle()
v1.start()

v2=car()
v2.start()
