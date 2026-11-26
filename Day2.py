#DAY 2 — DATA TYPES, COMPARISONS, AND SEQUENCES

#Topic 1 — Data Types and type()

#1. Display the Python type of each value: 25, 25.0, the text "25", and the Boolean value True.
print(25, type(25))

print(25.0, type(25.0))

print("25", type("25"))

print(True, type(True))


#2. Create a complex number with real part 10 and imaginary part 5. Display its type, its real part, and its imaginary part.
cplx_num = complex(10,5)
print(cplx_num, type(cplx_num))
print("Real part:", cplx_num.real)
print("Imaginary part:", cplx_num.imag)

#3. Display the types of the Boolean value False and the text "False".

print(False, type(False))


#4. Give a variable the number 10 and display its type. Give the same variable the text "Ten" and display its type again.
var = 10
print(var, type(var))

#Topic 2 — Boolean Values and Comparison Operators

#5. Two students scored 75 and 60. Display whether the scores are equal.

s1 = 75
s2 = 60
print("Are the scores equal?", s1 == s2)


#6. Two files are 8 MB and 5 MB. Display whether their sizes are different.
f1 = 8
f3 = 5
print("Different sizes?", f1 != f3)



#7. Ravi is 20 and Anita is 22. Display whether Ravi is younger than Anita and whether Anita is older than Ravi.

Ravi = 20
Anita = 22
print("Is Ravi younger than Anita?", Ravi < Anita)
print("Is Anita older than Ravi?", Anita > Ravi)




#8. A student scored 40 and the pass mark is 40. Display whether the score is greater than or equal to the pass mark.

score = 40
pass_mark = 40

print("Greater than equal :",score>=pass_mark)



#9. A bag weighs 15 kg and the limit is 15 kg. Display whether the bag's weight is less than or equal to the limit.


bag_weight_kgs = 15
limit_kgs = 15
print("Less than or equal to limit: ",bag_weight_kgs <= limit_kgs)



#Topic 3 — Order, Indexing, Slicing, and Length

#Use these names in order for questions 10–14:
#Raju, Ram, Krishna, Arun, John.

#10. Store the names in a list and display them in the given order.

names = ["Raju", "Ram", "Krishna", "Arun", "John"]
print(names)




#11. Display the third name using a positive index.

print(names[2])




#12. Display the second-last name using a negative index.

print(names[-2])


#13. Use one slice to display the first three names, then another slice to display the last two names.

print("First 3 names:",names[:3])
print("Last 2 names:",names[:-2])


#14. Display the total number of names. Then display the first name using indexing and a one-item list containing it using slicing.Show the type of both results.


print(len(names))



















