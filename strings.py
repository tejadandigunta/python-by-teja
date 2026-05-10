#Strings  - Session 3

first_name = 'Teja'             #valid

last_name = "Dandigunta"        #valid

address = """Door # 1
Mount Kailash
Landmark: Manasa sarovas
"""

first_name = "TEJA"
print(len(first_name))          # 4

#Indexing

first_name = "TEJA"

print(first_name[0])            #T
print(first_name[1])            #E
print(first_name[2])            #J
print(first_name[3])            #A

print(first_name[-1])           #A
print(first_name[-2])           #J
print(first_name[-3])           #E
print(first_name[-4])           #T

#Slicing

first_name = "TEJA"

print(first_name[0:3])     #from index 0, 3 characters
print(first_name[1:])      #from index 1 till the end
print(first_name[::2])     #Every second character
print(first_name[::-1])    #Reverse the string


#Operators

first_name = "TEJA"
last_name = "Dandigunta"

full_name = first_name + " " + last_name

print("ha" * 3)            # hahaha
print("-" * 10)            # ----------

print("TEJ" in "TEJA")     # True
print("TEJ" not in "TEJA") # False

first_name = "teja"
print(first_name.upper())       # TEJA

first_name = "TEJA"
print(first_name.lower())       # teja

first_name = "teja"
print(first_name.capitalize())  # Teja

Whitespace methods

text = "   hello   "
print(text.strip())    # "hello" — removes both sides
print(text.lstrip())   # "hello   " — left only
print(text.rstrip())   # "   hello" — right only


Search methods

text = "hello world"
print(text.find("world"))      # 6 — returns index, -1 if not found
print(text.count("l"))         # 3 — count occurrences
print(text.startswith("hel"))  # True
print(text.endswith("rld"))    # True


Modify methods

text = "hello world"
print(text.replace("world", "python"))  # hello python

Split & Join

# split — string to list

sentence = "apple,banana,mango"
fruits = sentence.split(",")     # ["apple", "banana", "mango"]

# join — list to string (opposite of split)

fruits = ["apple", "banana", "mango"]
print(" | ".join(fruits))  # apple | banana | mango

#String Check Methods


print("123".isdigit())      # True — all digits
print("abc".isalpha())      # True — all letters
print("abc123".isalnum())   # True — letters and digits
print("  ".isspace())       # True — all whitespace
print("Hello".isupper())    # False
print("hello".islower())    # True


age_input = input("Enter age: ")

if age_input.isdigit():
    age = int(age_input)
    print(f"Your age is {age}")
else:
    print("Please enter a valid number")

#Method Chaining

user_input = "  HELLO WORLD  "
cleaned = user_input.strip().lower().replace("world", "python")
print(cleaned)   # "hello python"

