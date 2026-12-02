# TOPICS-OPERATORS AND CONDITIONAL STATEMENTS
# 1. Store **72** as a student’s marks and display it. Assign **75** to the same variable and display it again.

marks  = 72
print("Student Marks:",marks)
marks = 75
print("Updated Student marks:",marks)

# 2. A student answered **8** questions correctly and earned **4** marks per correct answer. Add **5** bonus marks, subtract a **2**-mark penalty, and display the final score.

ans_qs = 8
crt_ans = 4
bonus = 5
penalty = 2
final = ans_qs*crt_ans+bonus-penalty
print("Final Score = ",final)

# 3. There are **23** chocolates, and each packet holds **5**. Use `/`, `//`, and `%` to display how many packets’ worth you have, how many complete packets you can fill, and how many chocolates are left.

chocolates = 23
pkt_holds = 5
print("I have ",chocolates/pkt_holds,"Packets")
print("I can fill ",chocolates//pkt_holds,"Packets")
print(chocolates%pkt_holds,"Chocolates left")

# 4. A square has a side length of **6**. Use the power operator to calculate and display its area.

sqr_len = 6
area = 6**2
print("Area of a Square having length 6 is",area)

# 5. A certificate requires at least **40 marks** and **75% attendance**. Use `and` to check whether a student with **72 marks** and **70% attendance** qualifies. Run it again with **75% attendance**.

rqr_marks = 40
rqr_attendance = 75
marks = 72
attendance = 70
if marks >= rqr_marks and attendance >= rqr_attendance:
  print("Eligible for certificate Issue")
else:
  print("Not eligible")

attendance = 75
if marks >= rqr_marks and attendance >= rqr_attendance:
  print("Eligible for certificate Issue")
else:
  print("Not eligible")

# 6. A practice session is open to students who score at least **80** on either of two tests. Use `or` to check whether a student who scored **75** and **85** can join.

score = 80
t1 = 75
t2 = 85
if t1 >= score or t2 >= score:
  print("Eligible to join")
else:
  print("Sorry you can't join")

# 7. Store `False` in a variable called `submitted`. Use `not` to display whether the assignment is pending. Change `submitted` to `True` and run it again.

submitted = False
print("Is assignment Pending?", not submitted)

submitted = True
print("Is assignment Pending?", not submitted)

# 8. A workshop list contains **Raju, Anita, and Arun**. Use `in` to check whether **Anita** is registered.

l = ["Raju","Anita","Arun"]
print(l)
print("Anita is present in Workshop :",'Anita' in l)

# 9. A waiting list contains **Meena** and **John**. Use `not in` to check whether **Varun** is absent from the list.

wait_l = ["Meena","John"]
print("Varun is absent:","Varun" not in wait_l)


# 10. Create a dictionary with the keys **name**, **age**, and **marks**. Use membership operators to check whether **marks** is a key and whether **section** is absent.

dict = {'name':'Ravi' ,'age':21 ,'marks':80 }
print("marks key is present in dict:",'marks' in dict)
print("Section key is absent in dict:",'section' not in dict)

# 11. Use `if` to display **“Distinction”** only when the score is at least **80**. Test your program with **85** and **75**.

rqr_score = 80
t1 = 85

if t1 >= rqr_score :
  print("Distinction at 85")
t2 = 75
if t2 >= rqr_score:
    print("Distinction at 75")

# 12. Use `if/else` to display **“Passed”** for a score of at least **40** and **“Failed”** otherwise. Test your program with **39** and **40**.

score = 40
t1 = 39
if t1 >= score:
  print("Passed")
else:
  print("Failed")
t2 = 40
if t2 >= score:
  print("Passed")
else:
  print("Failed")

# 13. A certificate requires at least **40 marks** and **75% attendance**. Use `if/else` and `and` to display **“Eligible”** or **“Not eligible”** for a student with **65 marks** and **74% attendance**. Run it again with **75% attendance**.

certificate_marks = 40
certificate_attendance = 75
stu_marks = 65
stu_attendance = 74
print("case 1")
if stu_marks >= certificate_marks and stu_attendance >= certificate_attendance:
  print("Eligible for Certificate")
else:
  print("Not Eligible")
#case 2:
print("Case 2")
stu_attendance = 75
if stu_marks >= certificate_marks  and stu_attendance >= certificate_attendance:
  print("Eligible for certificate")
else:
  print("Not Eligible")

# 14. A registration list contains **Raju, Ram, and Anita**. Use `if/else` and a membership operator to check for **Meena**. Display **“Registration found”** if she is in the list or **“Registration not found”** otherwise.

reg = ["Raju","Ram","Anita"]
if 'Meena' in reg:
  print("Registration Found:)")
else:
  print("Registration not found :(")


# 15. Use `if/elif/else` to display **“Distinction”** for marks of **80 or more**, **“Pass”** for marks from **40 to 79**, and **“Fail”** for marks below **40**. Test **85, 80, 79, 40, and 39**.

t1 = 85
t2 = 80
t3 = 79
t4 = 40
t5 = 39
#case 1:
print("Marks : ",t1)
if t1 >= 80:
  print("Distinction")
elif t1 >= 40:
  print("Pass")
else:
  print("Fail")
#case 2:
print("Marks : ",t2)
if t2 >= 80:
  print("Distinction")
elif t2 >= 40:
  print("Pass")
else:
  print("Fail")
#case 3:
print("Marks : ",t3)
if t3 >= 80:
  print("Distinction")
elif t3 >= 40:
  print("Pass")
else:
  print("Fail")
# case 4:
print("Marks : ",t4)
if t4 >= 80:
  print("Distinction")
elif t4 >= 40:
  print("Pass")
else:
  print("Fail")
  #case 5:
print("Marks : ",t5)
if t5 >= 80:
  print("Distinction")
elif t5 >= 40:
  print("Pass")
else:
  print("Fail")

# 16. A student scored **38** and received **3** bonus marks. Calculate and display the total. Then display **“Passed”** or **“Failed”** using **40** as the pass mark.

pass_mark = 40
stu_scor = 38
rec_bonus = 3
total = stu_scor + rec_bonus
print("Total Marks = ",total)
if total >= pass_mark:
  print("Passed")
else:
  print("Failed")

# 17. Use a ternary expression to save **“Pass”** or **“Fail”** based on whether the score is at least **40**. Display the result for a score of **65** and run it again with **35**.

scr = 65
result = "Pass:)" if scr>=40  else "Fail:("
print(result)
scr = 35
result = "Pass:)" if scr>=40 else "Fail:("
print(result)

# 18. A list contains **Raju** and **Anita**. Use a ternary expression to save **“Registered”** or **“Not registered”** based on whether **Arun** is in the list. Display the saved result.

l = ["Raju","Anita"]
reg = "Registered:)" if ('Arun' in l) else "Not Registered:("
print(reg)

# 19. A student can join a workshop if they are **18 or older** or have **parental permission**. Use `if/else` and `or` to check whether a **17-year-old** with permission can join. Run it again without permission.

age = 18
permission = True
s1 = 17
if s1>= age or permission == True:
  print("Eligible to join workshop:)")
else:
  print("Not Eligible")

# 20. An assignment has a submission status of `False`. Use `if` and `not` to display **“Please submit your assignment”** when it is pending. Change the status to `True` and run it again.

status = False
if not status:
  print("Please submit your assignment")
  
status = True
if not status:
  print("Please submit your assignment")