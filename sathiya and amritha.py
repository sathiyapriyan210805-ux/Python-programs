class Sathiya:
    def __init__(self, age, studies, field, work):
        self.age = age
        self.studies = studies
        self.field = field
        self.work = work


class Amritha(Sathiya):
    def __init__(self, age, studies, field, work):
        super().__init__(age, studies, field, work)

    def info(self):
        print("Age:", self.age)
        print("Studies:", self.studies)
        print("Field:", self.field)
        print("Work:", self.work)
        print("Helping his brother")


p1 = Amritha(20, "21", "DME, B.Tech", "Engineer")
p1.info()