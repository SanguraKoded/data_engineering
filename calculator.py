bill = float(input("Enter the Bill: "));
tip = float(input("Enter the tip in percentage: "));
total = str(bill+(bill*(tip/100)));
print("Your total bill is "+total);