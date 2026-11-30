<<<<<<< HEAD
#DAY 3 — STRINGS, LIST OPERATIONS, AND TUPLES

#Topic 1 — Strings: Indexing, Slicing, Concatenation, and replace()

#15. From the word "Python", display the first character, the last character, and the number of characters.

w = "Python"
print("First char :",w[0])
print("Last char :",w[-1])
print("Total chars:",len(w))


#16. Take a slice of "Python" that gives "yth" and display it.

w = "Python"
print("slice:",w[1:4])


#17. Store "Raju" and "Kumar" separately. Join them with one space and display the full name.


s1 = "Raju"
s2 = "Kumar"

j = s1 + " " + s2

print("Full name is",j)



#18. Start with "Raju Kumer". Use replace() to correct the surname to "Kumar". Save the result separately and display both strings.

name = "Raju Kumer"

print(name)

sname_rplc = name.replace("Kumer","Kumar")

print(sname_rplc)



#19. In the text "red red blue", replace every "red" with "green". Display the new text.
print("Also try Visualize to understand code.")
text = ("red red blue")
print(text)
updated = text.replace("red","green")
print(updated)

#Topic 2 — List CRUD: Create, Read, Update, and Delete

#Create and add
#20. Create a list containing Raju and Ram. Add Arun at the end and display the list.

list = ["Raju","Ram"]
print(list)
list.append("Arun")
print(list)

# 21. Create a list containing Raju, Ram, and Arun. Insert Anita immediately before Ram and display the list.

list = ["Raju","Ram","Arun"]
print(list)
list.insert(1,"Anita")
print(list)

# 22. Start with a list containing Raju and Ram. Add Anita and Arun as separate items using one call to extend(). Display the list.

list = ["Raju","Ram"]
list.extend(["Anita","Arun"])
print(list)

# Read
# 23. Create a list containing Ram, Anita, Ram, and Arun. Find the index of the first Ram and count how many times Ram appears.

list = ["Ram","Anita","Ram","Arun"]
print(list)
print("Index of Ram:",list.index("Ram"))
print("Count of Ram:",list.count("Ram"))

# 24. Store 70, 85, 90, and 75 in a list. Display the second mark,a slice containing the first two marks, and the list's length.

i = [70, 85, 90, 75]
print("Second mark:",i[1])
print("Slice of first 2 marks:",i[:2])
print("Length:",len(i))

# Update
# 25. Create a list containing Raju, Ram, and Anita. Replace Ram with Ramesh using its position. Display the list and its length.

l = ["Raju","Ram","Anita"]
l[1]="Ramesh"
print(l)
print(len(l))

# 26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest to highest and display the list.

l = [80,65,90,75]
print(l)
l.sort()
print(l)

# 27. Create a list containing 80, 65, and 90 in that order. Reverse its current order and display the list.

l = [80,65,90]
print("Orginal Order:",l)
l.reverse()
print("Reverse order:",l)

# Delete

# 28. Create a list containing Ram, Anita, Ram, and Arun. Remove the first Ram by value and display the remaining names.

n = ["Ram","Anita","Arun"]
print("Before removal:", n)
n.remove("Ram")
print("After removal:",n)

# 29. Create a list containing Raju, Ram, and Anita. Use pop() to remove the item at index 1. Display the removed item and the list.

n = ["Raju","Ram","Anita"]
print("Names:",n)
n.pop(1)
print("After Pop index 1:",n)

# 30. Create a list containing Raju, Ram, and Anita. Use pop() with no index. Display the removed item and the remaining list.

n = ["Raju","Ram","Anita"]
print("Names:",n)
n.pop()
print("After Pop index :",n)

# 31. Create a list containing Raju, Ram, Anita, and Arun. Use one del statement with a slice to delete the first two names.Display the remaining list.

n = ["Raju","Ram","Anita"]
print("Names:",n)
del(n[:2])
print("After deleting :",n)

# 32. Create a list with three names. Empty it using clear(), then display the list and its length.

n = ["Raju","Ram","Anita"]
print("Names:",n)
n.clear()
print("After clear() :",n)
print("Length:",len(n))


# Topic 3 — Tuples: Creation, Reading, and Immutability

# 33. Store 1920 and 1080 in a tuple. Display the type, the first value, the last value, and the length.

t = (1920,1080)
print(t)
print("Type:",type(t))
print("Frist num:",t[0])
print("Second num:",t[1])
print("Length :",len(t))

# 34. Create a tuple containing 80, 90, 80, and 75. Use a slice to display the last two scores as a tuple.

t = (80,90,80,75)
print(t)
print(t[:-2])

# 35. Use a tuple containing 80, 90, 80, and 75. Count how often 80 appears and find the index of its first occurrence.

t = (80,90,80,75)
print(t)
print("Count of 80:",t.count(80))
print("First Index of 80:",t.index(80))

# 36. Create a tuple containing only the score 80. Display the tuple and its type.

t = (80,)
print(t)
print(type(t))

# 37. Start with a tuple containing 70, 85, and 90. Create a new tuple with the first score corrected to 75 and the other scores in the same order. Display both tuples.

score = (70, 85, 90)
print(score)
s = (75,score[1:])
print(s)

=======
#DAY 3 — STRINGS, LIST OPERATIONS, AND TUPLES

#Topic 1 — Strings: Indexing, Slicing, Concatenation, and replace()

#15. From the word "Python", display the first character, the last character, and the number of characters.

w = "Python"
print("First char :",w[0])
print("Last char :",w[-1])
print("Total chars:",len(w))


#16. Take a slice of "Python" that gives "yth" and display it.

w = "Python"
print("slice:",w[1:4])


#17. Store "Raju" and "Kumar" separately. Join them with one space and display the full name.

s1 = "Raju"
s2 = "Kumar"
j = s1 + " " + s2
print("Full name is",j)


#18. Start with "Raju Kumer". Use replace() to correct the surname to "Kumar". Save the result separately and display both strings.

name = "Raju Kumer"
print(name)
sname_rplc = name.replace("Kumer","Kumar")
print(sname_rplc)


#19. In the text "red red blue", replace every "red" with "green". Display the new text.

text = "red red blue"
rplc = text.replace("red","green")
print(rplc)


#Topic 2 — List CRUD: Create, Read, Update, and Delete

#Create and add

#20. Create a list containing Raju and Ram. Add Arun at the end and display the list.
lst = ["Raju","Ram"]
print(lst)
lst.append("Arun")
print(lst)


#21. Create a list containing Raju, Ram, and Arun. Insert Anita immediately before Ram and display the list.

lst = ['Raju', 'Ram', 'Arun']
print(lst)
lst.insert(2,"Anita")
print(lst)


#22. Start with a list containing Raju and Ram. Add Anita and Arun as separate items using one call to extend(). Display the list.

list = ["Raju","Ram"]
print(list)

list.extend(["Anita"])
print(list)


#Read

#23. Create a list containing Ram, Anita, Ram, and Arun. Find the index of the first Ram and count how many times Ram appears.

list = ['Ram', 'Anita', 'Ram','Arun']
print(list)
print("Index of Ram:",list.index("Ram"))
print("Count of Ram:",list.count("Ram"))


#24. Store 70, 85, 90, and 75 in a list. Display the second mark, a slice containing the first two marks, and the list's length.

marks = [70,85, 90 , 75]
print("Second mark:",marks[1])
print("Slice of first 2 marks:",marks[:2])
print("Length of list:",len(marks))


#Update
#25. Create a list containing Raju, Ram, and Anita. Replace Ram with Ramesh using its position. Display the list and its length.

n = ['Raju', 'Ram', 'Anita']
print(n)
n.remove(n[1])
print(n)
n.insert(n[1],"Ramesh")
print(n)


#26. Put 80, 65, 90, and 75 in a list. Sort the marks from lowest to highest and display the list.

num = [80,65, 90,75]
num.sort()
print(num)


#27. Create a list containing 80, 65, and 90 in that order. Reverse its current order and display the list.

l = [80,65,90]
print(l)
l.reverse()
print(l)


#Delete
#28. Create a list containing Ram, Anita, Ram, and Arun. Remove the first Ram by value and display the remaining names.

l = ["Ram","Anita","Ram","Arun"]
print(l)
l.remove("Ram")
print(l)


#29. Create a list containing Raju, Ram, and Anita. Use pop() to remove the item at index 1. Display the removed item and the list.

l = ["Raju", "Ram", "Anita"]
r_l = l.pop(1)
print("Updated_list:",l)
print("Removed_index1:",r_l)


#30. Create a list containing Raju, Ram, and Anita. Use pop() with no index. Display the removed item and the remaining list.

l = ["Raju","Ram","Anita"]
p = l.pop()
print(l)
print("Pop index:",p)

#31. Create a list containing Raju, Ram, Anita, and Arun. Use one del statement with a slice to delete the first two names.Display the remaining list.

l = ["Raju","Ram","Arun"]
print(l)
del l[:2]
print(l)


#32. Create a list with three names. Empty it using clear(), then display the list and its length.

names = ["Ravi","Sures","Rao"]
print(names)
names.clear()
print(names)
print("Length = ",len(names))


#Topic 3 — Tuples: Creation, Reading, and Immutability

# 33. Store 1920 and 1080 in a tuple. Display the type, the first value, the last value, and the length.

t = (1920,1080)
print(t)
print(type(t))
print(t[0])
print(t[-1])
print(len(t))

# 34. Create a tuple containing 80, 90, 80, and 75. Use a slice to display the last two scores as a tuple.

t = (80,90,80,75)
print(t)
print(t[:-2])
print(type(t))

# 35. Use a tuple containing 80, 90, 80, and 75. Count how often 80 appears and find the index of its first occurrence.

t = (80,90,80,75)
print(t)
print(t.count(80))
first_index = t.index(80)

#36. Create a tuple containing only the score 80. Display the tuple and its type.

s = (80,)
print("Tuple:",s)
print("Type:",type(s))


#37. Start with a tuple containing 70, 85, and 90. Create a new tuple with the first score corrected to 75 and the other scores in the same order. Display both tuples.


t = (70, 85, 90)
print("ORG_TUPLE:", t)
new_t = (75,t[1:])
print("Modified:" ,new_t)





>>>>>>> 563b6356e925efd8269676d5a4baa52e4e218330
