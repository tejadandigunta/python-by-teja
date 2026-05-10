#Variables and datatypes

employee_name = input("Enter employee name ")
employee_age = int(input("Enter employee age "))
current_ctc = float(input("Enter current ctc "))
referral = bool(input("Enter referral status "))
offered_ctc = current_ctc * 1.5


print("Employee details::")

print(f"Employee name is {employee_name}")
print(f"Employee age is {employee_age}")
print(f"Employee current ctc is {current_ctc}")
print(f"Employee offered ctc is {offered_ctc}")
print(f"Referral is {referral}")