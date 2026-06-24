"""5. Smart Warehouse Dispatch System

A warehouse decides dispatch strategy based on stock availability, priority level, and delivery distance.

If stock is at least 100, then check priority. If high priority, then check distance. If distance is up to 200, dispatch immediately; otherwise use fast courier. If priority is not high, then check if stock is at least 300. If yes, bulk dispatch; otherwise normal dispatch. If stock is less than 100, then check if stock is at least 50. If yes, and priority is high, partially dispatch; otherwise hold. If stock is below 50, mark out of stock.

Input:
Stock = 120
Priority = high
Distance = 300

Output:
Dispatch Status = Dispatch via Fast Courier"""

st=int(input("Stock= "))
pri=input("Priority(high/not high)= ").lower()
dis=int(input("Distance= "))
if st>=100:
    if pri=="high":
        if dis<=200:
            status="Dispatch Immediately"
        else:
            status="Dispatch via fast courier"
elif pri=="not high":
    if st>=300:
        status="Bulk Dispatch"
    else:
        status="Normal Dispatch"
elif st<100:
    if st>=50:
        if pri=="high":
            status="partially dispatch"
        else:
            status="hold"
elif st<50:
    status="out of stock"
print("Dispatch Status= ",status)