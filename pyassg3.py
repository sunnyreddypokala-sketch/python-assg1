# ps1c.py
# Assignment 1 – Part C
# Finding the Right Savings Rate Using Bisection Search

ANNUAL_RETURN = 0.04
SEMI_ANNUAL_RAISE = 0.07
TOTAL_COST = 1_000_000
DOWN_PAYMENT_PORTION = 0.25
MONTHS = 36
TOLERANCE = 100

starting_salary = float(input("Enter the starting salary: "))
down_payment = TOTAL_COST * DOWN_PAYMENT_PORTION

# First check if saving 100% is enough
current_savings = 0.0
annual_salary = starting_salary
monthly_salary = annual_salary / 12

for month in range(1, MONTHS + 1):
    current_savings += current_savings * (ANNUAL_RETURN / 12)
    current_savings += monthly_salary
    if month % 6 == 0:
        annual_salary += annual_salary * SEMI_ANNUAL_RAISE
        monthly_salary = annual_salary / 12

if current_savings < down_payment - TOLERANCE:
    print("It is not possible to pay the down payment in three years.")
else:
    low = 0
    high = 10000
    steps = 0

    while high - low > 1:
        steps += 1
        mid = (low + high) // 2
        savings_rate = mid / 10000

        current_savings = 0.0
        annual_salary = starting_salary
        monthly_salary = annual_salary / 12

        for month in range(1, MONTHS + 1):
            current_savings += current_savings * (ANNUAL_RETURN / 12)
            current_savings += monthly_salary * savings_rate
            if month % 6 == 0:
                annual_salary += annual_salary * SEMI_ANNUAL_RAISE
                monthly_salary = annual_salary / 12

        if current_savings < down_payment:
            low = mid
        else:
            high = mid

    best_rate = high / 10000

    print("Best savings rate:", format(best_rate, ".4f"))
    print("Steps in bisection search:", steps)
