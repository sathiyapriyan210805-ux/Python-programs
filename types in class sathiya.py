class animal():
    def sound(self):
        print("animals make sound")

class dog(animal):
    def sound(self):
        print("dogs barks")

a1=dog()
a1.sound()

class bird(animal):
    def sound(self):
        print("birds sing")
b1=bird()
b1.sound()

a0=animal()
a0.sound()
