"""15. Smart Parking System

A smart parking system charges based on vehicle type and parking duration:

* Bike → ₹10/hour
* Car → ₹20/hour
* Bus → ₹50/hour
  If parking duration exceeds 5 hours, an additional ₹100 penalty is applied.

Write a Python program to calculate total parking fee.

Input:
Enter vehicle type: Car
Enter hours parked: 6

Output:
Total Parking Fee: ₹220"""

type=input("Enter Vehicle type: ")
hr=int(input("enter hours parked: "))
if type=="bike":
    fee=10
elif type=="car":
    fee=20
else:
    fees=50
parking_fee=fee*hr
if hr>5:
    penalty=100
else:
    penalty=0
total_fee=parking_fee+penalty
print("Total Parking fee: ₹",total_fee)