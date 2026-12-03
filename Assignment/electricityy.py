category = input("Enter consumer category (Domestic/Commercial/Heavy Load): ")
units = int(input("Enter units consumed: "))

if category.lower() == "domestic":
    rate = 5
elif category.lower() == "commercial":
    rate = 8
elif category.lower() == "heavy load":
    rate = 12
else:
    print("Invalid consumer category")
    exit()

if units <= 120:
    bill = 0
else:
    bill = (units - 120) * rate

print("Consumer Category:", category)
print("Units Consumed:", units)
print("Rate per Unit: \u20b9.", rate)
print("Electricity Bill: \u20b9.", bill)