print("Welcome to LightCalc")
units_price = input("Units Price? ")
units_amount = input("Units Amount? ")

total_amount = int(units_price) * int(units_amount)

# Choose Currency

print("\nChoose currency:")
print("1. Naira (₦)")
print("2. Dollar ($)")
print("3. Pound (£)")

currency_choice = input("Enter choice: ")

if currency_choice == "1":
    currency = "₦"
elif currency_choice == "2":
    currency = "$"
elif currency_choice == "3":
    currency = "£"
else:
    currency = "₦"  # default

print("\n=== RESULT ===")
print(f"{currency}{total_amount}")
