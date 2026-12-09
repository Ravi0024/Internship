# Python Assignments – File Handling & Exception Handling

# Part 1: File Handling 
# 1. Create a file named college.txt and write your college name, department and year of study into it.

with open("college.txt", "w") as file:
    file.write("College Name: National Institute of Technology\n")
    file.write("Department: Computer Science\n")
    file.write("Year of Study: 2nd Year\n")
print("Details saved to college.txt")


# 2. Write a program to read a file and display its content in lowercase.

with open("college.txt", "r") as file:
    content = file.read()
    print(content.lower())


# 3. Create a file containing 10 city names and display the names one by one.

cities = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", 
          "Kolkata", "Pune", "Jaipur", "Ahmedabad", "Lucknow"]

with open("cities.txt", "w") as file:
    for city in cities:
        file.write(city + "\n")

with open("cities.txt", "r") as file:
    for line in file:
        print(line.strip())


# 4. Write a program to count the number of lines in a given text file.

with open("cities.txt", "r") as file:
    lines = file.readlines()
    print("Total number of lines:", len(lines))


# 5. Create a file containing five numbers and calculate their sum by reading the file.

with open("numbers.txt", "w") as file:
    file.write("10\n20\n30\n40\n50\n")

total = 0
with open("numbers.txt", "r") as file:
    for line in file:
        total += int(line.strip())

print("Sum of numbers:", total)


# 6. Write a program to read a file and display only the words that start with the letter 'A'.

with open("sample.txt", "w") as file:
    file.write("Apple and banana are amazing fruits in Asia.")

with open("sample.txt", "r") as file:
    words = file.read().split()
    for word in words:
        if word.lower().startswith('a'):
            print(word)

# 7. Create a file named shopping.txt and store five shopping items. Add three more items without deleting the existing content.

with open("shopping.txt", "w") as file:
    file.write("Milk\nBread\nEggs\nRice\nSugar\n")

with open("shopping.txt", "a") as file:
    file.write("Butter\nTea\nCoffee\n")

print("Updated shopping list successfully.")

# 8. Write a program to find the smallest number from numbers stored in a text file.

with open("numbers.txt", "r") as file:
    nums = [int(line.strip()) for line in file if line.strip()]
    print("Smallest number:", min(nums))

# 9. Read a text file and count the number of uppercase and lowercase letters.

upper_count = 0
lower_count = 0

with open("college.txt", "r") as file:
    text = file.read()
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)

# 10. Write a program to search for a student's name in a file and display its line number.

with open("students.txt", "w") as file:
    file.write("Rahul\nPriya\nAmit\nSneha\n")

search_name = input("Enter student name to search: ")
found = False

with open("students.txt", "r") as file:
    for line_num, line in enumerate(file, start=1):
        if line.strip().lower() == search_name.lower():
            print(f"Found '{search_name}' at line {line_num}")
            found = True
            break

if not found:
    print("Student not found.")

# 11. Create two files containing different names. Combine their contents into a third file.

with open("file1.txt", "w") as f1:
    f1.write("Alice\nBob\n")
with open("file2.txt", "w") as f2:
    f2.write("Charlie\nDavid\n")

with open("file1.txt", "r") as f1, open("file2.txt", "r") as f2, open("combined.txt", "w") as out:
    out.write(f1.read() + f2.read())

print("Files combined into combined.txt")

# 12. Write a program to copy only even numbers from one file into another file.

with open("all_nums.txt", "w") as f:
    f.write("1\n2\n3\n4\n5\n6\n7\n8\n")

with open("all_nums.txt", "r") as infile, open("even_nums.txt", "w") as outfile:
    for line in infile:
        num = int(line.strip())
        if num % 2 == 0:
            outfile.write(str(num) + "\n")

print("Even numbers copied.")

# 13. Read a file containing student names and marks. Display the names of students who scored more than 60.

with open("marks.txt", "w") as f:
    f.write("Aarav,75\nDiya,58\nRohan,82\nMeera,49\n")

with open("marks.txt", "r") as f:
    for line in f:
        name, mark = line.strip().split(",")
        if int(mark) > 60:
            print(name)

# 14. Write a program to replace a specific word in a file with a new word and save the updated content.

with open("sample.txt", "r") as f:
    content = f.read()

old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

updated_content = content.replace(old_word, new_word)

with open("sample.txt", "w") as f:
    f.write(updated_content)

print("Word replaced successfully.")

# 15. Read a text file and display the words in alphabetical order.

with open("sample.txt", "r") as f:
    words = f.read().split()
    words.sort(key=str.lower)
    for word in words:
        print(word)



# Part 2: Exception Handling 

# 16. Write a program to accept two numbers and handle division by zero.

try:
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))
    print("Result:", a / b)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

# 17. Accept a user's age and handle invalid input using ValueError.

try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)
except ValueError:
    print("Error: Please enter a valid integer for age.")

# 18. Write a program to access the 10th element of a list containing only five elements. Handle the exception.

items = [10, 20, 30, 40, 50]
try:
    print(items[9])
except IndexError:
    print("Error: List index out of range.")

# 19. Create a program that accepts a number and calculates its square. Handle invalid input.

try:
    num = float(input("Enter a number: "))
    print("Square:", num ** 2)
except ValueError:
    print("Error: Invalid input. Please enter a numeric value.")

# 20. Write a program to access a dictionary key that does not exist and handle KeyError.

student = {"name": "Kiran", "grade": "A"}
try:
    print(student["age"])
except KeyError:
    print("Error: The specified key does not exist in the dictionary.")

# 21. Create a calculator that handles invalid numeric input and division by zero.

try:
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        print("Result:", num1 + num2)
    elif op == "-":
        print("Result:", num1 - num2)
    elif op == "*":
        print("Result:", num1 * num2)
    elif op == "/":
        print("Result:", num1 / num2)
    else:
        print("Invalid operator.")
except ValueError:
    print("Error: Invalid numeric input.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# 22. Write a program to convert five user-entered values into integers. Handle invalid values without stopping the remaining conversions.

valid_integers = []
for i in range(5):
    val = input(f"Enter value {i + 1}: ")
    try:
        valid_integers.append(int(val))
    except ValueError:
        print(f"'{val}' is not a valid integer. Skipping.")

print("Converted integers:", valid_integers)

# 23. Create a program that accepts a username and raises a ValueError if it contains numbers.

try:
    username = input("Enter username: ")
    if any(char.isdigit() for char in username):
        raise ValueError("Username cannot contain numbers.")
    print("Valid username:", username)
except ValueError as e:
    print("Error:", e)

# 24. Write a program using try, except, else, and finally to perform an arithmetic operation.

try:
    x = int(input("Enter number 1: "))
    y = int(input("Enter number 2: "))
    result = x / y
except (ValueError, ZeroDivisionError) as e:
    print("Operation failed:", e)
else:
    print("Division successful. Result:", result)
finally:
    print("Execution completed.")

# 25. Create a custom exception called InvalidAgeError. Raise it when the entered age is less than 18.

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above.")
    print("Access granted.")
except InvalidAgeError as e:
    print("Custom Error:", e)
except ValueError:
    print("Please enter a valid number.")

# 26. Write a program that accepts a list of numbers and handles TypeError when an invalid data type is encountered.

mixed_list = [10, 20, "thirty", 40]
total = 0

for item in mixed_list:
    try:
        total += item
    except TypeError:
        print(f"Skipping invalid data type: {item}")

print("Total of valid numbers:", total)

# 27. Create a custom exception called InsufficientBalanceError and use it in a simple money withdrawal program.

class InsufficientBalanceError(Exception):
    pass

balance = 5000
try:
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        raise InsufficientBalanceError("Withdrawal amount exceeds available balance.")
    balance -= amount
    print("Withdrawal successful. Remaining balance:", balance)
except InsufficientBalanceError as e:
    print("Transaction Failed:", e)
except ValueError:
    print("Invalid amount entered.")


# Part 3: Combined Practical Tasks 

# 28. Student Attendance Recorder
# Accept student names and attendance status (Present/Absent). Store the details in a file and display all attendance records.

with open("attendance.txt", "a") as file:
    n = int(input("How many students to record? "))
    for _ in range(n):
        name = input("Student Name: ")
        status = input("Status (Present/Absent): ")
        file.write(f"{name}: {status}\n")

print("\n--- Attendance Records ---")
with open("attendance.txt", "r") as file:
    print(file.read())

# 29. Daily Task Manager
# Allow users to enter their daily tasks and save them in a file. Provide an option to view all previously saved tasks.

while True:
    choice = input("\n1. Add Task\n2. View Tasks\n3. Exit\nChoose: ")
    if choice == "1":
        task = input("Enter task: ")
        with open("tasks.txt", "a") as f:
            f.write(task + "\n")
        print("Task saved.")
    elif choice == "2":
        try:
            with open("tasks.txt", "r") as f:
                print("\n--- Your Tasks ---")
                print(f.read())
        except FileNotFoundError:
            print("No tasks found yet.")
    elif choice == "3":
        break

# 30. Number Analyzer
# Accept numbers from a user and save them in a file. Read the file and display the largest, smallest and average values. Handle invalid inputs.

numbers = []
print("Enter numbers (type 'done' to finish):")
while True:
    entry = input("> ")
    if entry.lower() == "done":
        break
    try:
        num = float(entry)
        numbers.append(num)
    except ValueError:
        print("Invalid input. Enter a number or 'done'.")

with open("analyzed_nums.txt", "w") as f:
    for n in numbers:
        f.write(str(n) + "\n")

with open("analyzed_nums.txt", "r") as f:
    saved_nums = [float(line.strip()) for line in f]

if saved_nums:
    print("Largest:", max(saved_nums))
    print("Smallest:", min(saved_nums))
    print("Average:", sum(saved_nums) / len(saved_nums))

# 31. Simple Banking Application
# Store account holder details and balance in a file. Allow users to deposit and withdraw money. Handle invalid amounts and insufficient balance.

class InsufficientBalanceError(Exception):
    pass

# Initialize account file if not present
with open("account.txt", "w") as f:
    f.write("Ravi Kumar,1000.0")

with open("account.txt", "r") as f:
    name, bal_str = f.read().split(",")
    balance = float(bal_str)

try:
    action = input(f"Welcome {name}. Balance: {balance}. Deposit (D) or Withdraw (W)? ").upper()
    amt = float(input("Enter amount: "))
    if amt <= 0:
        raise ValueError("Amount must be positive.")

    if action == "D":
        balance += amt
    elif action == "W":
        if amt > balance:
            raise InsufficientBalanceError("Insufficient funds.")
        balance -= amt
    else:
        print("Invalid option.")

    with open("account.txt", "w") as f:
        f.write(f"{name},{balance}")
    print("Updated Balance:", balance)

except (ValueError, InsufficientBalanceError) as e:
    print("Error:", e)

# 32. Movie Collection Manager
# Store movie names and release years in a file. Allow users to add movies, view all movies and search for a particular movie.

while True:
    choice = input("\n1. Add Movie\n2. View All\n3. Search Movie\n4. Exit\nChoice: ")
    if choice == "1":
        title = input("Movie Name: ")
        year = input("Release Year: ")
        with open("movies.txt", "a") as f:
            f.write(f"{title} ({year})\n")
    elif choice == "2":
        try:
            with open("movies.txt", "r") as f:
                print("\n--- Movie Collection ---")
                print(f.read())
        except FileNotFoundError:
            print("Collection is empty.")
    elif choice == "3":
        query = input("Search movie title: ").lower()
        found = False
        try:
            with open("movies.txt", "r") as f:
                for line in f:
                    if query in line.lower():
                        print("Found:", line.strip())
                        found = True
            if not found:
                print("Movie not found.")
        except FileNotFoundError:
            print("No movies saved yet.")
    elif choice == "4":
        break

# 33. Exam Result Management
# Accept student names and marks for three subjects. Calculate total and average marks and save the results in a file. Handle invalid marks.

try:
    name = input("Enter student name: ")
    m1 = float(input("Marks in Subject 1: "))
    m2 = float(input("Marks in Subject 2: "))
    m3 = float(input("Marks in Subject 3: "))

    if any(m < 0 or m > 100 for m in (m1, m2, m3)):
        raise ValueError("Marks must be between 0 and 100.")

    total = m1 + m2 + m3
    avg = total / 3

    with open("results.txt", "a") as f:
        f.write(f"{name} | Total: {total} | Average: {avg:.2f}\n")
    print("Result saved successfully.")

except ValueError as e:
    print("Invalid input:", e)

# 34. Password Storage Application
# Accept usernames and passwords from users and store them in a file. Validate password length and handle invalid entries using exception handling.

try:
    user = input("Enter username: ")
    pwd = input("Enter password (min 8 characters): ")

    if len(pwd) < 8:
        raise ValueError("Password is too short. Must be at least 8 characters.")

    with open("credentials.txt", "a") as f:
        f.write(f"{user}:{pwd}\n")
    print("Credentials saved securely.")

except ValueError as e:
    print("Validation Error:", e)

# 35. Simple Billing System
# Accept product names, quantities and prices. Calculate the final bill and save the bill details in a text file. Handle invalid quantities and prices.

try:
    product = input("Product Name: ")
    qty = int(input("Quantity: "))
    price = float(input("Unit Price: "))

    if qty <= 0 or price < 0:
        raise ValueError("Quantity must be positive and price cannot be negative.")

    total_bill = qty * price

    with open("bill.txt", "w") as f:
        f.write("--- RECEIPT ---\n")
        f.write(f"Product: {product}\n")
        f.write(f"Quantity: {qty}\n")
        f.write(f"Unit Price: {price:.2f}\n")
        f.write(f"Total Amount: {total_bill:.2f}\n")

    print("Bill generated and saved to bill.txt.")

except ValueError as e:
    print("Billing Error:", e)

