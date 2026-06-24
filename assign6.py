"""6. Company Bonus Distribution System
A company wants to calculate bonuses for employees based on their years of experience:

* More than 10 years → 20% bonus
* 5 to 10 years → 10% bonus
* 2 to 5 years → 5% bonus
* Less than 2 years → No bonus

Write a Python program to calculate the bonus amount.

Input:
Enter salary: 50000
Enter years of experience: 6

Output:
Bonus Amount: ₹5000"""
 
salary=float(input("Enter salary: "))
year=int(input("Enter Years of experience: "))
if year>10:
   bonus = salary*0.20
elif year>=5:
    bonus = salary*0.10
elif year>=2:
    bonus = salary*0.05
else:
    bonus = 0
print("Bonus Amount: ₹",bonus)



