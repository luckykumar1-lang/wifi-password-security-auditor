from password_checker import check_password_strength

print("====================================")
print(" Wi-Fi Password Security Auditor")
print("====================================")

password = input("Enter your Wi-Fi password: ")

strength, score, suggestions = check_password_strength(password)

print("\nResult")
print("-" * 30)
print(f"Strength : {strength}")
print(f"Score    : {score}/5")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print(f"- {suggestion}")
else:
    print("\nExcellent! Your password is strong.")