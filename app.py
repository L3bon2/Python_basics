"""age = 23
full_name = "Le Bon Tulinabo Nambuli"
first_name = "Le Bon"
middle_name = "Tulinabo"
last_name = "Nambuli"
print(age)
print (f"My name is {full_name}")"""

"""name = "John Smith"
age = 20
status = "New patient"
print(f"We checked in a patient called: {name}")
print(f"He is {age}")
print(f"He is a {status}")"""

name = input("What is your name? ")
# whenever we call an input function,
# this function will call a value as a string even if it enters a number
print ('Hello ' + name)

# whenever we call an input function,
# this function will call a value as a string even if it enters a number
birth_year = input ("Enter your birth year: ") # here the output will be an string type

#age = 2025 - birth_year
# we cannot subtract an integer with a string
# In order for this line of code to be executed
# without getting any error we have to convert
# the string data into a int or vice versa

age = 2025 - int(birth_year)
# here we have the string data converted
# into a integer data and the same
# procedure applies for data types convertion


print(age)

# String methods or Capabilities
name = "le bon"
name.upper() # to write the string in upper case
name.find("o") # to  find a character in the string
name.replace("for", "4") # to replace something in our string with something else




