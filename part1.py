#Charge for the food using input with validation
while True:
    try:
        charges = float(input("Charge for food:\n"))
        if charges < 0:
            print("Charge is negative!")
        else:
            break
    except ValueError:
        print("Invalid input, enter a numeric value.")

# Calculating tax
print("The amount for 18% tip is ${:.2f} and 7% sales tax is ${:.2f}".format(charges * 0.18, charges * 0.07))
print("The total amount is: ${:.2f}".format(charges + charges * 0.18 + charges * 0.07))

input("Enter a key to exit...")
