num1 = input("First: ") # here we are dealing with a string due to the input function
num2 = input("Second: ") # same here
#sum = num1 + num2 # here we will ge a wrong sum
# because we are concatenating two strings.
# For instance, when we combine "30" + "20"
# we're going to get "3020" because we are concatenating two strings
# WE HAVE TO CONVERT THE TWO  STRINGS INTO
# INTEGERS OR FLOATS DEPENDING ON THE NUMBERS.

sum = int(num1) + float(num2)
print(f"Sum:{sum}")

