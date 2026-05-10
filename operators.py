

# Arithmetic Operators
# + — addition
# - — subtraction
# * — multiplication
# / — division (always returns float)
# // — floor division (returns int)
# % — modulus / remainder
# ** — exponentiation (no Math.pow() needed)


print(2 + 3)     # 5
print(5 - 1)     # 4
print(3 * 5)     # 15
print(10 / 3)    # 3.3333
print(10 // 3)   # 3
print(10 % 3)    # 1
print(2 ** 3)    # 8

# Assignment Operators
# = assign
# +=, -=, *=, /=, //=, %=, **=
# No ++ or -- in Python

x = 10
x += 5    # x = x + 5    -> x = 15

x=10
x *= 2   # x = x * 2   -> x = 20

#  Comparison Operators
# ==, !=
# >, <, >=, <=
# No === in Python — == already compares value and type behavior
# Result is always bool

print(5 == "5")   # False
print(5 != 3)     # True

#  Logical Operators
# and
# or
# not

age = 20
has_driving_license = True

print(age >= 18 and has_driving_license)   # True
print(age < 18 and has_driving_license)   # False


print(age < 18 or has_driving_license)     # True
print(not has_driving_license)              # False

# Identity & Membership Operators

# Identity
# is
# is not

x = None
print(x is None)      # True — correct way to check None
print(x == None)      # works but not recommended

# Membership
#
# in — checks if value exists
# not in

name = "python"
print("py" in name)        # True
print("pn" in name)        # False


print("java" not in name)  # True

fruits = ["apple", "mango", "banana"]
print("mango" in fruits)   # True
print("orange" in fruits)  # False

#  Operator Precedence

# ** → * / // % → + - → comparisons → not → and → or

print(2 + 3 * 4)      # 14 — not 20
print((2 + 3) * 4)    # 20

# Always use (), no need to memorize
