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



