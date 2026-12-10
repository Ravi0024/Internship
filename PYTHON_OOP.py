# PYTHON OOP —  PRACTICE TASK
# BASIC CLASS AND OBJECT

# 1. Movie Details
# Create a Movie class with title, director, and release year. Create two movie objects and display their details.

class Movie:
    def __init__(self, title, director, release_year):
        self.title = title
        self.director = director
        self.release_year = release_year

    def display_details(self):
        print(f"Title: {self.title}, Director: {self.director}, Release Year: {self.release_year}")

m1 = Movie("Inception", "Christopher Nolan", 2010)
m2 = Movie("The Matrix", "Lana Wachowski, Lilly Wachowski", 1999)
m1.display_details()
m2.display_details()

# 2. Laptop Information
# Create a Laptop class with brand, RAM, and storage. Add a method to display the specifications.
class Laptop:
    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def display_specs(self):
        print(f"Brand: {self.brand}, RAM: {self.ram}GB, Storage: {self.storage}GB")

l1 = Laptop("Dell", 16, 512)
l2 = Laptop("HP", 8, 256)
l1.display_specs()
l2.display_specs()

# 3. Restaurant Menu Item
# Create a MenuItem class with item name and price. Create multiple items and display their details.
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_item(self):
        print(f"Item: {self.name}, Price: ${self.price:.2f}")

m3 = MenuItem("Burger", 109.99)
m4 = MenuItem("Pizza", 195.99)
m3.display_item()
m4.display_item()

# 4. Bookstore Inventory
# Create a BookItem class with title and quantity. Add a method to display the available stock.

class BookItem:
    def __init__(self, title , quantity):
        self.title = title
        self.quantity = quantity
    def display_stock(self):
        print(f"Title: {self.title}, Available Stock: {self.quantity}")
b1 = BookItem("The Great Gatsby", 10)
b2 = BookItem("To Kill a Mockingbird", 5)
b1.display_stock()
b2.display_stock()


# CONSTRUCTOR AND METHODS

# 5. Electricity Bill
# Create an ElectricityBill class with customer name and units consumed. Use __init__() to initialize the values. Add a method to calculate the bill using a rate per unit.

class ElecticityBill:
    def __init__(self, customer_name, units_consumed):
        self.customer_name = customer_name
        self.units_consumed = units_consumed
    def calculate_bill(self, rate_per_unit):
        bill_amount = self.units_consumed * rate_per_unit
        print(f"Customer: {self.customer_name}, Units Consumed: {self.units_consumed}, Bill Amount: ${bill_amount:.2f}")
c1 = ElecticityBill("John Doe", 150)
c1.calculate_bill(0.12)  # Assuming rate per unit is $0.12
c2 = ElecticityBill("Jane Smith", 200)
c2.calculate_bill(0.12)  # Assuming rate per unit is $0.

# 6. Travel Ticket
# Create a Ticket class with passenger name, destination, and fare. Add a method to display the ticket information.

class Ticket:
    def __init__(self, passenger_name, destination, fare):
        self.passenger_name = passenger_name
        self.destination = destination
        self.fare = fare

    def display_ticket(self):
        print(f"Passenger: {self.passenger_name}, Destination: {self.destination}, Fare: ${self.fare:.2f}")

t1 = Ticket("Ravi", "Vijayawada", 750.00)
t2 = Ticket("Teja", "Hyderabad", 900.00)
t1.display_ticket()
t2.display_ticket()

# 7. Exam Result
# Create an ExamResult class with student name and marks in three subjects. Add methods to calculate total marks and average marks.

class ExamResult:
    def __init__(self, student_name, marks_subject1, marks_subject2, marks_subject3):
        self.student_name = student_name
        self.marks_subject1 = marks_subject1
        self.marks_subject2 = marks_subject2
        self.marks_subject3 = marks_subject3

    def calculate_total(self):
        total_marks = self.marks_subject1 + self.marks_subject2 + self.marks_subject3
        return total_marks

    def calculate_average(self):
        average_marks = self.calculate_total() / 3
        return average_marks
s1 = ExamResult("Mahi", 85, 90, 78)
s2 = ExamResult("Bhasha", 92, 88, 95)
print(f"{s1.student_name}: Total = {s1.calculate_total()}, Average = {s1.calculate_average():.2f}")
print(f"{s2.student_name}: Total = {s2.calculate_total()}, Average = {s2.calculate_average():.2f}")

# 8. Shopping Cart Item
# Create a CartItem class with product name, unit price, and quantity. Add a method to calculate the total cost.

class CartItem:
    def __init__(self, product_name, unit_price, quantity):
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity

    def calculate_total_cost(self):
        total_cost = self.unit_price * self.quantity
        return total_cost
p1 = CartItem("Laptop", 1200.00, 2)
p2 = CartItem("Headphones", 150.00, 3)
print(f"{p1.product_name}: Total Cost = ${p1.calculate_total_cost():.2f}")  
print(f"{p2.product_name}: Total Cost = ${p2.calculate_total_cost():.2f}")


# ENCAPSULATION

# 9. Digital Wallet
# Create a DigitalWallet class with a private balance. Add methods to add money, spend money, and display the balance. Reject invalid amounts and spending beyond the available balance.

class DigitalWallet:
    def __init__(self):
        self.__balance = 0.0

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Added ${amount:.2f} to wallet. New balance: ${self.__balance:.2f}")
        else:
            print("Invalid amount. Please add a positive value.")

    def spend_money(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Spent ${amount:.2f}. Remaining balance: ${self.__balance:.2f}")
        else:
            print("Invalid spending amount or insufficient balance.")

    def display_balance(self):
        print(f"Current balance: ${self.__balance:.2f}")
b = DigitalWallet()
b.add_money(100)   

# 10. Student Attendance
# Create an Attendance class with a private number of attended classes. Add methods to mark attendance and display the attendance count. Do not allow the count to be reduced.

class Attendance:
    def __init__(self):
        self.__attended_classes = 0

    def mark_attendance(self):
        self.__attended_classes += 1
        print(f"Attendance marked. Total attended classes: {self.__attended_classes}")

    def display_attendance(self):
        print(f"Total attended classes: {self.__attended_classes}")
a = Attendance()
a.mark_attendance()

# 11. Employee Leave Balance
# Create an EmployeeLeave class with a private leave balance. Add methods to request leave and display the remaining balance. Reject requests that exceed the available leave.

class EmployeeLeave:
    def __init__(self, initial_balance):
        self.__leave_balance = initial_balance

    def request_leave(self, days):
        if 0 < days <= self.__leave_balance:
            self.__leave_balance -= days
            print(f"Leave approved for {days} days. Remaining leave balance: {self.__leave_balance} days")
        else:
            print("Invalid leave request or insufficient leave balance.")

    def display_leave_balance(self):
        print(f"Remaining leave balance: {self.__leave_balance} days")
e = EmployeeLeave(15)
e.request_leave(5)

# INHERITANCE

# 12. Appliance Types
# Create an Appliance parent class with brand and power rating. Create WashingMachine and Microwave child classes with their own additional attributes.

class Appliance:
    def __init__(self, brand, power_rating):
        self.brand = brand
        self.power_rating = power_rating
    def display_info(self):
        print(f"Brand: {self.brand}, Power Rating: {self.power_rating}W")
a1 = Appliance("LG", 1500)
a1.display_info()
a2 = Appliance("Samsung", 1200)
a2.display_info()

# 13. Library Members
# Create a LibraryMember parent class with member name and membership ID. Create RegularMember and PremiumMember child classes with different borrowing limits.

class LibraryMember:
    def __init__(self, member_name, membership_id):
        self.member_name = member_name
        self.membership_id = membership_id
    def display_member_info(self):
        print(f"Member Name: {self.member_name}, Membership ID: {self.membership_id}")
l1 = LibraryMember("Alice", "M001")
l2 = LibraryMember("Bob", "M002")   
l1.display_member_info()
l2.display_member_info()

# 14. Course Types
# Create a Course parent class with course name and duration. Create OnlineCourse and ClassroomCourse child classes with their own additional details. Use super() to initialize common attributes.

class Course:
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def display_course_info(self):
        print(f"Course Name: {self.course_name}, Duration: {self.duration} weeks")
c1 = Course("Python Programming", 8)
c1.display_course_info()
c2 = Course("Data Science", 12)
c2.display_course_info()

# POLYMORPHISM AND ABSTRACTION

# 15. Notification System
# Create EmailNotification, SMSNotification, and AppNotification classes. Each class should have a send() method that displays a different message. Call the method for each object in a loop.

class EmailNotification:
    def send(self):
        print("Sending Email Notification...")

class SMSNotification:
    def send(self):
        print("Sending SMS Notification...")

class AppNotification:
    def send(self):
        print("Sending App Notification...")

notifications = [EmailNotification(), SMSNotification(), AppNotification()]

for n in notifications:
    n.send()