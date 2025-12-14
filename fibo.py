
first=0
second=1
series=int(input("enter number of term"))
for i in range(series):
    print(first,end=",")
    next=first+second
    first=second
    second=next
