"""14. Online Course Fee System

An online platform offers courses with fixed fees:

* Programming → ₹5000
* Design → ₹4000
* Marketing → ₹3000
  Discount is applied based on user type:
* Student → 20% discount
* Working Professional → 10% discount
* Others → No discount

Write a Python program to calculate final course fee.

Input:
Enter course category: Programming
Enter user type: Student

Output:
Final Course Fee: ₹4000"""


course=input("Enter course category: ")
type=input("Enter user type: ")
if course=="Programming":
    fees=5000
elif course=="Design":
    fees=4000
else:
    fees=3000
if type=="Student":
    discount=fees*0.20
elif type=="Working Professional":
    discount=fees*0.10
else:
    discount=0
final_fees=fees-discount
print("Final course fees: ₹",final_fees)