# ==========================================
# 1. Conditional Logic (Flowchart - Page 19)
# ==========================================
age = int(input("Enter age: "))
charge = float(input("Enter base charge: "))

if age < 16:
    charge = 7
elif age >= 65:
    charge = charge * 0.5  # Senior discount rate
else:
    charge = charge        # Standard base charge

print("Calculated Charge:", charge)
print("+" * 35)
