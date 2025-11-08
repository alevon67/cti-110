# Amari Winston
# Travel expense calculator
# Calculates and displays travel expenses

print("This program calculates and displays travel expenses")
print()

budget = int(input("Enter Budget: "))
print()

location = (input("Enter your travel destination: "))
print()

gas = int(input("How much do you think you will spend on gas? "))
print()

accomodation = int(input("Approximately, how much will you need for accomodation/hotel? "))
print()

food = int(input("Last, how much do you need for food? "))
print()

print("----------Travel Expenses----------")
print("Location:", location)
print("Initial Budget: ", budget)

print()

print("Fuel: ", gas)
print("Accomodation: ", accomodation)
print("Food: ", food)

print()

sum1 = (budget)
sum2 = (gas + accomodation + food)

final_result = (sum1 - sum2)

print("Remaining Balance: ", final_result)