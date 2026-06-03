def passorfail(num):
    if num <= 35:
        print("Pass")
    elif num <= 70:
        print("Average")
    else:
        print("Good")

student = int(input("Enter mark: "))

passorfail(student)
