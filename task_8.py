def validate_age(age):
    if not (0 <= age <= 150):
        return "invalid"
    if age < 18:
        return "minor"
    elif age < 65:
        return "adult"
    else:
        return "senior"

x = 10
y = 20
z = 30

if x < y < z:
    print("Increasing sequence")