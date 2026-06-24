"""4. E-Learning Course Access System

An online learning platform grants access based on subscription type, course progress, and test score.

If subscription is premium, then check progress. If progress is at least 80, then check test score. If score is at least 70, unlock certificate; otherwise allow retry. If progress is less than 80, ask to complete course. If subscription is basic, then check progress. If progress is at least 50, allow limited access; otherwise lock content. If subscription is neither, deny access.

Input:
Subscription = premium
Progress = 85
Test Score = 65

Output:
Access Status = Retry Test"""

sub=input("Subcription= ").lower()
progress=int(input("Progress= "))
ts=int(input("Test score= "))
if sub=="premium":
    if progress>=80:
        if ts>=70:
            status="Unlock Certificate"
        else:
            status="Retry"
elif progress<80:
    status="Complete Course"
elif sub=="Basic":
    if progress>=50:
        status="Limited access"
    else: 
        status="Lock content"
elif sub=="neither":
    status="deny access"
print("Access Status= ",status)