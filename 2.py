"""2. University Admission System

A university decides admission based on marks, entrance score, and category of the student.

If marks are 70 or above, then check entrance score. If entrance score is 80 or above, then check category. If general, admit; otherwise admit with scholarship. If entrance score is less than 80, then check if marks are 85 or above. If yes, admit under management quota; otherwise reject. If marks are below 70, then check if category is not general and marks are at least 60. If yes, check entrance score. If it is 70 or above, waitlist; otherwise reject. If none of these conditions match, reject.

Input:
Marks = 72
Entrance Score = 85
Category = general

Output:
Admission Status = Admitted"""

marks=int(input("Marks: "))
es=int(input("Entrance Marks: "))
c=input("Category: (general/other)=").lower()
if marks>=70:
    if es>=80:
        if c=="general":
            status="Admitted"
        else:
            status="Admit with Scholarship"
elif es<80:
    if marks>=85:
        status="Admit under management quota"
    else:
        status="reject"
elif marks<70:
    if c!="general" and mark<=60:
        if es>=70:
            status="Waitlist"
        else:
            status="rejected"
    else:
        status="rejected"
     
print("Admission Status: ",status)