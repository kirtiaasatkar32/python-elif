"""13. Employee Performance Appraisal System
A company evaluates employees based on performance rating (1–5):

* 5 → 25% salary hike
* 4 → 20% salary hike
* 3 → 10% salary hike
* 2 → 5% salary hike
* 1 → No hike
  If salary is below ₹20000 and rating is 4 or above, an additional ₹2000 bonus is given.

Write a Python program to calculate revised salary.

Input:
Enter salary: 18000
Enter rating: 4

Output:
Revised Salary: ₹23600"""

salary=float(input("Enter Salary: "))
rating=int(input("Enter rating: "))
if rating==5:
    hike_per=25
elif rating==4:
    hike_per=20
elif rating==3:
    hike_per=10
elif rating==2:
    hike_per=5
else:
   hike_per=0

hike_amt=salary*hike_per//100
new_salary=salary+hike_amt
if salary<200000 and rating>=4:
    bonus=2000
    new_salary=salary+bonus
print("Revised Salary: ₹",new_salary)