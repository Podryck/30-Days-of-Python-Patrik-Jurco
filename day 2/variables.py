# Day 2: 30 Days of python programming
# exercise 1
"""
first_name = "Patrik"
last_name = "Jurčo"
full_name = first_name + " " + last_name
country = "Slovakia"
city = "Hlohovec"
age = 24
year = 2001
is_married = False
is_true = True
is_light_on = True
has_dog, has_cat = True, True
"""

"""
# exercise 2
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(has_dog))
print(type(has_cat))

print(len(first_name))

if len(first_name) > len(last_name):
    print("first_name is longer")
elif len(first_name) < len(last_name):
    print("last_name is longer")
else:
    print("first_name and last_name are equal")
"""
"""
num_one = 5
num_two = 4

adding = num_one + num_two
print(adding)

substracting = num_one - num_two
print(substracting)

multiply = num_one * num_two
print(multiply)

dividing = num_one / num_two
print(dividing)

modulus = num_one % num_two
print(modulus)

power = num_one**num_two
print(power)

floor_division = num_one // num_two
print(floor_division)

r = int(input("Whats the r of a circle?: "))

area_of_circle = 3.14 * (r**2)
print(area_of_circle)

circum_of_circle = 2 * 3.14 * r
print(circum_of_circle)

"""

first_name = input("What's your first name?: ")
last_name = input("What's your second name?: ")
country = input("What's your country of origin?: ")
age = input("What's your age?: ")

print(
    "Your name is "
    + first_name
    + " "
    + last_name
    + ". You are from country named "
    + country
    + ". You are "
    + age
    + " years old."
)
