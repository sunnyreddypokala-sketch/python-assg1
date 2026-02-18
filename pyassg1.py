#ps1a.py
#Assignment 1 – Part A
# calculate number of months required to save for a house down payment
ANNUAL_RETURN = 0.04
DOWN_PAYMENT_PORTION = 0.25
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: ") )
total_cost = float(input("Enter the cost of your dream home: "))
current_savings = 0.0
monthly_salary = annual_salary / 12
down_payment = total_cost * DOWN_PAYMENT_PORTION
months = 0
while current_savings < down_payment:
        current_savings += current_savings * (ANNUAL_RETURN / 12)
        current_savings += monthly_salary * portion_saved
        months += 1

print("Number of months:", months)
