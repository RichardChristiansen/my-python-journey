# 1. Get the inputs from the user
bill_amount = input("How much was the bill? ")
tip_percentage = input("What percentage tip would you like to leave (e.g., 15)? ")

# 2. Convert the text inputs into numbers
# We use float() instead of int() because bills usually have decimals (like 25.50)
bill_float = float(bill_amount)
tip_int = int(tip_percentage)

# 3. Do the math
# Tip amount = (Bill * Tip Percentage) / 100
tip_total = (bill_float * tip_int) / 100
final_total = bill_float + tip_total

# 4. Show the results
print(f"The tip amount is: ${tip_total}")
print(f"Your total bill is: ${final_total}")
