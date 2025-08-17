try:
    total_bill = float(input("Enter the total bill amount: "))
    tip_percent = float(input("Enter tip percentage (e.g., 10 for 10%): "))
    num_people = int(input("Enter the number of people: "))
    if total_bill < 0:
        print("❌ Bill amount cannot be negative.")
    elif tip_percent < 0:
        print("❌ Tip percentage cannot be negative.")
    elif num_people <= 0:
        print("❌ Number of people must be greater than zero.")
    else:
        total_with_tip = total_bill + (total_bill * tip_percent / 100)
        names = []
        for i in range(num_people):
            name = input(f"Enter name of person {i+1}: ")
            names.append(name if name.strip() != "" else f"Person{i+1}")
        share = total_with_tip / num_people
        print("\n✅ Bill Split Summary:")
        print(f"Total bill (without tip): ₹{total_bill:.2f}")
        print(f"Tip added: {tip_percent}%")
        print(f"Total bill (with tip): ₹{total_with_tip:.2f}")
        print(f"Each person pays: ₹{share:.2f}\n")
        for name in names:
            print(f"{name} should pay: ₹{share:.2f}")

except ValueError:
    print("❌ Invalid input! Please enter numeric values only.")
