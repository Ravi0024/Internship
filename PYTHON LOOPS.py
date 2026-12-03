# PYTHON LOOPS 
# BASIC FOR LOOP
# 1. Print the numbers from 1 to 20 using a for loop.

for i in range(1,21):
  print(i)

# 2. Print the numbers from 20 down to 1 using a for loop.

for i in range(20,0,-1):
  print(i)

# 3. Print all even numbers between 1 and 50 using a for loop.

for i in range(0,51, 2):
  print(i)

# 4. Print all odd numbers between 1 and 30 using a for loop.

print("ODD NUMBERS")
for i in range(1,30,2):
  print(i)

# 5. Given a list of names, use a for loop to print each name on a separate line.
#    Example list: ["Asha", "Ravi", "Meena", "Kiran"]

names = ["Asha", "Ravi", "Meena", "Kiran"]
for name in  names:
  print(name)

# RANGE() AND CALCULATIONS
# 6. Print the numbers from 5 to 15 using range().

print("numbers between (5,15)")
for i in range(5,15):
  print(i)

# 7. Print the multiples of 3 from 3 to 30 using range() with a step.

for i in range (3,30,3):
  print(i)

# 8. Ask the user for a number and print its multiplication table from 1 to 10.

n = int(input("Enter a number for table:"))
print(f"{n} Table")
for i in range(1,11):
  print(f"{n}x{i} == {n*i}")

# 9. Find the sum of numbers from 1 to 100 using a for loop.

total = 0
for i in range(1, 101):
    total += i
print("Sum:", total)

# 10. Count how many vowels are present in a word entered by the user.

word = input("Enter a word:")
vowels = "aeiouAEIOU"
count = 0 
for char in word:
    if char in vowels:
        count += 1
print("Number of vowels:", count)


# WHILE LOOP
# 11. Print the numbers from 1 to 10 using a while loop.

i = 1
while i <= 10:
   print(i)
   i += 1

# 12. Print a countdown from 10 to 1 using a while loop, then print "Time's up!".

i = 10
while i >= 1:
    print(i)
    i -= 1
print("Times'up")

# 13. Ask the user to enter numbers repeatedly. Stop when the user enters 0.

number = int(input("Enter a number (0 to stop): "))
while number != 0:
    number = int(input("Enter a number (0 to stop): "))

# 14. Keep asking the user to enter a password until they enter "python123".
#     Then display "Login successful!".

password = input('Enter password: ')
while password != "python123":
    password = input('Enter password: ')
print("Login successful!")

# BREAK, CONTINUE AND PASS
# 15. Print numbers from 1 to 10, but stop the loop when the number reaches 7.
#     Use break.

for i in range(1,11):
   if i == 7:
      break
   print(i)

# 16. Print numbers from 1 to 10, but skip 5.
#     Use continue.

for i in range(1,11):
   if i == 5:
      continue
   print(i)

# 17. Write a for loop that uses pass as a placeholder, then print
#     "Program completed" after the loop.

for i in range(5):
   pass
print("Program completed")


# NESTED LOOPS
# 18. Use nested loops to display 3 rows, with 4 numbers in each row.
#     Display the row number and the number within that row.

for i in range(1, 4):
    for j in range(1, 5):
        print(f"Row {i}, Number {j}")

# 19. Use nested loops to print this pattern:
#     *
#     * *
#     * * *

for i in range(1, 4):
    for j in range(i):
        print("*", end=" ")
    print()  # Move to the next line after each row

# 20. Use nested loops to print this pattern:
#     1
#     1 2
#     1 2 3
#     1 2 3 4

for i in range(1,5):
  for j in range(1,i+1):
    print(j, end=" ")
  print()  # Move to the next line after each row
