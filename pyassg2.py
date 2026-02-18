#ps1b.py
#Assignment 1 – Part B
#calculate months required with semi-annual salary rate
ANNUAL_RETURN = 0.04
DOWN_PAYMENT_PORTION = 0.25

annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: ") )
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float( input("Enter the semi-annual raise, as a decimal: "))
current_savings = 0.0
monthly_salary = annual_salary / 12
down_payment = total_cost * DOWN_PAYMENT_PORTION
months = 0
while current_savings < down_payment:
        current_savings += current_savings * (ANNUAL_RETURN / 12)
        current_savings += monthly_salary * portion_saved
        months += 1
        if months % 6 == 0:
            annual_salary += annual_salary * semi_annual_raise
            monthly_salary = annual_salary / 12

print("Number of months:", months)
