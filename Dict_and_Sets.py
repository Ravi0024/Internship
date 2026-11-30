# PART A — DICTIONARIES
# Create and read

# 1. Store Raju's name, age 24, and marks 85 in a dictionary. Display his marks using the key "marks".

d = {'name':'Raju','age':'24','marks':'85'}
print(d)
print(type(d))

# 2. Create a dictionary with Anita's name and marks 90. Use get() to read her section. Display "Section not assigned" if the key is missing.

Anitha = {'name':'Anita','marks':90}
get_section = Anitha.get('section', 'Section not assigned')
print(get_section)

# 3. Create a dictionary with Meena's name, age 21, and marks 88. Display the keys, values, and key–value pairs separately using keys(), values(), and items().

Meena = {'name':'Meena','age':21,'marks':88}
print(Meena)
print("Keys = ", Meena.keys())
print("Values = ", Meena.values())
print("Key-Values = ",Meena.items())


# Add and update
# 4. Create a dictionary with Arun's name and marks 78. Add a city field with the value "Hyderabad" using key assignment. Display the dictionary.

Arun = {'name':'Arun','marks':78}
print(Arun)
Arun.update({'city':"Hyderabad"})
print(Arun)

# 5. Create a dictionary with Raju's name. Use setdefault() to add section A. Call it again for the same key with default section B. Display the dictionary after each call.

Raju = {'name':'Raju'}
Raju.setdefault('section','A')
print(Raju)
Raju.setdefault('section','B')
print(Raju)

# 6. Create a dictionary with Anita's name and marks 82. Change her marks to 92 using key assignment. Display the record before and after the correction.

Anita = {'name':'Anita','marks':82}
print("Before correction:",Anita)
Anita['marks'] = 92
print("After correction:",Anita)

# 7. Create a dictionary with Meena's name and marks 88. Use one call to update() to change her marks to 95 and add section B. Display the result.

Meena = {'name':'Meena','marks':88}
print(Meena)
Meena.update({'marks':95, 'section':'B'})
print(Meena)

# Delete
# For questions 8–11, start with a fresh dictionary with these fields in this order: name = Raju, marks = 85, section = A, city = Hyderabad.
# 8. Delete the section entry using del. Display the remaining record.

d = {'name':'Raju','marks':85,'section':'A','city':"Hyderabad"}
print("Before:",d)
del d['section']
print("After:",d)   

# 9. Remove the marks entry using pop(). Display the returned value and the remaining record.

d = {'name':'Raju','marks':85,'section':'A','city':"Hyderabad"}
print("Before pop :",d)
d.pop('marks')
print("After pop :",d)

# 10. Use popitem() once. Display the returned pair and the remaining record.

d = {'name':'Raju','marks':85,'section':'A','city':"Hyderabad"}
print("Before pop item :",d)
d.popitem()
print("After pop item :",d)

# 11. Empty the dictionary using clear(). Display the dictionary and its length.

d = {'name':'Raju','marks':85,'section':'A','city':"Hyderabad"}
print("Before clear :",d)
d.clear()
print("After clear :",d)


# PART B — SETS
# Create, read, and update
# 12. Store Raju, Anita, Raju, Arun, and Anita in a list. Convert it to a set. Display the number of registrations in the list and the number of unique names in the set.

names = ['Raju', 'Anita', 'Raju', 'Arun', 'Anita']
print("list = ",names)
print("no.of reg in list:",len(names))
print(type(names))
unq = set(names)
print("After conv into set:",unq)
print("no.of unique names:",len(unq))

# 13. Create an empty set. Use add() to add Kiran twice. Display how many values the set contains.

s = set()
print(s)
print(type(s))
s.add('kiran')
print(s)
s.add('kiran')
print(s)

# 14. Create a set with Raju, Anita, and Arun. Display whether Anita is present and whether Meena is present.

n = ('Raju','Anita','Arun')
print(n)
print("whether Anita is present:",'Anita' in n)
print("whether Meena is present:",'Meena' in n)

# 15. Start with a set containing Raju and Anita. Use update() to add Meena, John, and Raju in one call. Display the resulting set and its length.

s = ('Raju',"Anita")
print(s)
update_set = {'Meena','John','Raju'}
s = set(s)
s.update(update_set)
print("After update:",s)
print("Length of the set:",len(s))

# 16. A set contains Raju, Anita, and Arun. Correct Arun to Varun. Display whether Arun and Varun are present after the correction.

a = {'Raju','Anita','Arun'}
print("Before Correction:",a)
a.remove('Arun')
a.add("Varun")
print("After Correction:",a)


# Delete
# 17. Create a set containing pen, pencil, and eraser. Use remove() to delete pencil. Display the remaining values.

s = {'pen','pencil','eraser'}
print("Stationary = ",s)
s.remove('pencil')
print("After Remove:",s)

# 18. Create a set containing Delhi, Pune, and Kochi. Use discard() with Mumbai. Display the set's length before and after the call.

c = {'Delhi','Pune','Kochi'}
print("Before Discard:",c)
print("Len before discard:",len(c))
c.discard('Mumbai')
print("After Discard:",c)
print("Length after discard:",len(c))

# 19. Create a set containing notes.txt, report.pdf, and photo.png. Use pop() to take out any one file name. Display the returned file name and the files still waiting.

p = {'notes.txt','report.pdf','photo.png'}
print("Before pop:",p)
p.pop()
print("After pop:",p)


# 20. Create a set containing red, green, and blue. Use clear() and display the set's length.

c = {'red','green','blue'}
print("Colors = ",c)
c.clear()
print("After clear:",c)
print("Length of set After clear():",len(c))
