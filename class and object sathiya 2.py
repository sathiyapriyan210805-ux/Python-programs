class lecturer:
    def __init__(self,name,age,field,experience):
        self.name=name
        self.age=age
        self.field=field
        self.experience=experience
    def display (self):
        print("name:",self.name)
        print("age",self.age)
        print("field",self.field)
        print("experience",self.experience) 

teacher1=lecturer("jagan",32,"mechanical eng",9)
teacher2=lecturer("pushpa",33,"ECE eng",6)
teacher3=lecturer("kalaimani",38,"ECE eng",12)
teacher4=lecturer("subitha",31,"ECE eng",4)

teacher1.display()
teacher2.display()
teacher3.display()
teacher4.display()


