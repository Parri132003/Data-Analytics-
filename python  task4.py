# task --> for same below scenario accept 10 users input and store
#the data in dictionary
#by usiny any of this in a program (whlie,for) in same  scenario

users = {}

print("------------------- BMI Calculation -------------------")

for i in range(10):

    name = input("Enter the name: ")

    while True:
        try:
            weight = int(input("Enter the weight in kgs: "))
            height = float(input("Enter the height in metres: "))

            if weight > 0 and height > 0:
                break
            else:
                print("Value must be positive")

        except Exception as e:
            print(e)

    bmi = weight / (height ** 2)

    if bmi < 18.5:
        category = "Underweight --> Eat well"
    elif bmi >= 18.5 and bmi <= 24.9:
        category = "Healthy --> Keep consistent"
    elif bmi >= 25 and bmi <= 29.9:
        category = "Overweight --> Start Exercising"
    else:
        category = "Obese Category"

    users[name] = {
        "weight": weight,
        "height": height,
        "bmi": bmi,
        "category": category
    }

print("\n------ User Details -------")

for name, data in users.items():
    print("Name:", name)
    print("Weight:", data["weight"])
    print("Height:", data["height"])
    print("BMI:", round(data["bmi"], 2))
    print("Category:", data["category"])
    print("---------")








