'''
1
# Student Marks File Manager

# Open file in write mode
with open("marks.txt", "w") as file:

    # Accept marks for 5 students
    for i in range(5):
        try:
            mark = int(input("Enter student mark: "))

            if 0 <= mark <= 100:
                file.write(str(mark) + "\n")
                print("Mark saved successfully")
            else:
                print("Invalid mark")

        except ValueError:
            print("Invalid mark")


# Open file in read mode
print("Saved Marks:")

with open("marks.txt", "r") as file:
    for mark in file:
        print(mark.strip())

2.

# Expense Tracker

# Create and open the file in write mode
with open("expenses.txt", "w") as file:

    # Accept expenses for 5 entries
    for i in range(1, 6):
        try:
            expense = float(input(f"Enter expense {i}: "))

            if expense > 0:
                file.write(str(expense) + "\n")
            else:
                print("Invalid expense. Please enter a number.")

        except ValueError:
            print("Invalid expense. Please enter a number.")


# Read expenses from the file
print("Expenses:")

total = 0

try:
    with open("expenses.txt", "r") as file:

        for line in file:
            expense = float(line)
            print(expense)
            total = total + expense

    print("Total expense:", total)

except FileNotFoundError:
    print("Expense file not found.")


3.
print("---------- Student Attendance Manager ----------")

# Create and open file in write mode
with open("attendance.txt", "w") as file:

    # Accept attendance for 5 students
    for i in range(5):
        try:
            name = input("Enter student name: ")
            status = input("Enter attendance (P/A): ").upper()

            if status == "P" or status == "A":
                file.write(name + "," + status + "\n")
            else:
                print("Invalid attendance status.")

        except Exception as e:
            print("Invalid input:", e)


# Read attendance records
try:
    with open("attendance.txt", "r") as file:

        print("\nPresent Students:")

        for line in file:
            name, status = line.strip().split(",")

            if status == "P":
                print(name)

except FileNotFoundError:
    print("Attendance file not found.")


4.

print("---------- Product Inventory Manager ----------")

# Add products to the file
with open("inventory.txt", "a") as file:

    for i in range(3):
        try:
            product = input("Enter product name: ")
            quantity = int(input("Enter quantity: "))

            if quantity >= 0:
                file.write(product + "," + str(quantity) + "\n")
            else:
                print("Quantity must be greater than or equal to 0.")

        except ValueError:
            print("Invalid quantity. Please enter a number.")


# Read and display inventory
try:
    with open("inventory.txt", "r") as file:

        print("\nCurrent Inventory:")

        for line in file:
            product, quantity = line.strip().split(",")
            print(product, "-", quantity)

        # Search product
        search = input("\nEnter product to search: ")

        file.seek(0)
        found = False

        for line in file:
            product, quantity = line.strip().split(",")

            if product == search:
                print(search, "is available.")
                print("Quantity:", quantity)
                found = True
                break

        if found == False:
            print(search, "is not available.")

except FileNotFoundError:
    print("Inventory file not found.")

'''
5.
try:
    passed = 0
    failed = 0
    total = 0
    count = 0

    with open("students.txt", "r") as file:

        for line in file:
            line = line.strip()

            try:
                name, mark = line.split(",")
                mark = int(mark)

                if mark >= 50:
                    result = "Pass"
                    passed += 1
                else:
                    result = "Fail"
                    failed += 1

                total += mark
                count += 1

                print(name, "-", mark, "-", result)

            except ValueError:
                name = line.split(",")[0]
                print("Invalid mark for", name)

    if count > 0:
        average = total / count
    else:
        average = 0

    print("------------------------")
    print("Result Summary")
    print("------------------------")
    print("Passed students:", passed)
    print("Failed students:", failed)
    print("Average mark:", average)

except FileNotFoundError:
    print("students.txt file not found.")





































