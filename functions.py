
#Function
def calculate_percentage():
    marks = 540
    subjects = 6
    percentage = marks / subjects
    print(f"Result: {percentage}")

calculate_percentage()  # Result: 90


#Function with arguments
def calculate_percentage(marks, subjects):
    percentage = marks / subjects
    print(f"Result: {percentage}")

calculate_percentage(540, 6)  # Result: 90
calculate_percentage(510, 6)  # Result: 85

#Function with keyword arguments
calculate_percentage(6, 540)  #Incorrect result
calculate_percentage(subjects=6, marks=540)


#Function with default arguments
def calculate_percentage(marks, subjects=6):
    percentage = marks / subjects
    print(f"Result: {percentage}")

calculate_percentage(540)  # sum: 90
calculate_percentage(400, 5)     # sum: 80


#Function with arbitrary arguments
def welcome_kids(*kids):
    for kid in kids:
        print(f"Welcome {kid}")

welcome_kids("buji")
#output:
#Welcome buji

welcome_kids("buji", "bulli")
#output:
#Welcome buji
#Welcome bulli

welcome_kids("buji", "bulli", "pilli")
#output:
#Welcome buji
#Welcome bulli
#Welcome pilli


















