class mctr():
    def __int__(self):
        self.name="Enter the name of the student :"
        self.registernumber="Enter the register number of the student :"
    def display(self):
        print("name:",self.name)
        print("register number:",self.registernumber)

student=mctr()
student2=mctr()

student.name="sathiyapriyan"
student.registernumber="23mtl003"

student2.name="amritha"
student2.registernumber="24ucc002"


student.display()
student2.display()
