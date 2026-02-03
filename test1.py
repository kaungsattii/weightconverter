# weight converter program

weight = float(input("Enter weight:"))
unit = input("kilograms or pounds? (k/p):")

if unit == "k" or unit == "K":
    converted = weight * 2.205
    unit_converted = "pounds"
    print(f"You are {round(converted, 1)} {unit_converted}")
    
elif unit == "p" or unit == "P":
    converted = weight / 2.205
    unit_converted = "kilograms"    

    print(f"You are {round(converted, 1)} {unit_converted}")

else:
    print("Invalid unit!")

# end of the weight converter program 