# PYTHON FUNCTIONS
# BASIC FUNCTION PRACTICE
def person(name,age):
  print(f"my name is {name} and my age is {age}")
person('Ravi',21)

# 2. Write a function that takes a number and returns its last digit.

def last_digit(num):
    return num % 10 
print(last_digit(1234))  

# 3. Write a function that takes a number and returns the sum of its digits.

def sod(num):
  return sum(int(digit) for digit in str(num))
print(sod(1234))

# 4. Write a function that takes a number and returns the number with its digits reversed.

def reverse(num):
    return int(str(num)[::-1])
print(reverse(1234))   

# 5. Write a function that checks whether a number is a palindrome.

def is_palindrome(num):
    return str(num) == str(num)[::-1]   
print("The given number is palindrome:",is_palindrome(12321))  


# STRING FUNCTIONS
# 6. Write a function that takes a string and returns it in reverse order.

def str_reverse(s):
   return s[::-1]
print("The reversed string is:", str_reverse("Hello World"))

# 7. Write a function that counts the vowels in a string.

def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)
print("The number of vowels in the string is:", count_vowels("Hello World"))

# 8. Write a function that checks whether a string contains only digits.

def is_digit_string(s):
    return s.isdigit()
print("The string contains only digits:", is_digit_string("12345"))


# 9. Write a function that takes a sentence and returns the number of words in it.

def count_words(sentence):
    return len(sentence.split())


# LIST FUNCTIONS
# 10. Write a function that takes a list and returns its smallest value.

def smallest_value(lst):
    return min(lst)     
print("The smallest value in the list is:", smallest_value([5, 2, 8, 1, 9]))

# 11. Write a function that takes a list and returns the sum of its positive numbers.

def sum_positive(lst):
    return sum(num for num in lst if num > 0)   
print("The sum of positive numbers in the list is:", sum_positive([5, -2, 8, -1, 9]))

# 12. Write a function that counts how many times a given value appears in a list.

def count_occurrences(lst, value):
    return lst.count(value)
print("The value appears", count_occurrences([1, 2, 3, 2, 4, 2], 2), "times in the list.")

# 13. Write a function that returns a new list containing only the even numbers from a given list.

def filter_even(lst):
    return [num for num in lst if num % 2 == 0]
print("The even numbers in the list are:", filter_even([1, 2, 3, 4, 5, 6]))

# 14. Write a function that takes a list of names and returns the longest name.

def longest_name(names):
    return max(names, key=len)
print("The longest name in the list is:", longest_name(["Alice", "Bob", "Charlie", "David"]))


# CALCULATION FUNCTIONS
# 15. Write a function that converts a temperature from Celsius to Fahrenheit.

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
print("The temperature in Fahrenheit is:", celsius_to_fahrenheit(25))

# 16. Write a function that calculates the area of a circle using its radius.

def area_of_circle(radius):
    import math
    return math.pi * radius ** 2
print("The area of the circle is:", area_of_circle(5))

# 17. Write a function that calculates the final price after applying a discount percentage.

def final_price(price, discount_percentage):
    discount_amount = price * (discount_percentage / 100)
    return price - discount_amount
print("The final price after discount is:", final_price(100, 20))

# 18. Write a function that takes a number and returns its multiplication table up to 10.

def multiplication_table(num):
    return [num * i for i in range(1, 11)]
print("The multiplication table for 5 is:", multiplication_table(5))


# LOGIC AND COMBINED FUNCTIONS
# 19. Write a function that checks whether a number is prime.

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
print("Is 17 a prime number?:", is_prime(17))

# 20. Create a library fine calculator using functions:
#     - One function calculates the fine based on days late.
#     - One function displays the fine details.
#     - Call both functions for a sample book return.

def calculate_fine(days_late):
    fine_per_day = 5  # Assuming the fine is $5 per day late
    return days_late * fine_per_day

def display_fine_details(days_late):
    fine = calculate_fine(days_late)
    print(f"Days late: {days_late}")
    print(f"Fine: ${fine:.2f}")

# Call the functions for a sample book return
display_fine_details(3)
