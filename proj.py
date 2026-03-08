# Program to check if a student can enroll in Raj's class

age = int(input("Enter your age: "))

if age >= 10 and age <= 20:
    print("You are allowed to enroll in the class.")

elif age >= 21 and age <= 23:
    print("You are very close to the allowed age, but you cannot enroll.")

elif age < 10:
    print("You are too young to enroll in this class.")

else:
    print("You are too old to enroll in this class.")