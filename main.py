import random

# Input section
registered = input("Are you done with the online registration? (yes/no): ").lower()
medical = input("Do you have medical clearance from the clinic? (yes/no): ").lower()
grade = int(input("Enter your grade level (7-10): "))
section = input("Enter your section: ").title()

teams = ["Blue Bears", "Red Bulldogs", "Yellow Tigers", "Green Hornets"]

# Eligibility checking
if registered != "yes":
    print("❌ You are NOT eligible.")
    print("👉 Please complete the online registration.")

elif medical != "yes":
    print("❌ You are NOT eligible.")
    print("👉 Please secure a medical clearance.")

elif grade < 7 or grade > 10:
    print("❌ You are NOT eligible.")
    print("👉 Only Grades 7 to 10 can join.")

else:
    team = random.choice(teams)

    print("\n🎉 Congratulations! You are ELIGIBLE!")
    print(f"Grade {grade} - {section}")
    print(f"You are part of the {team}")