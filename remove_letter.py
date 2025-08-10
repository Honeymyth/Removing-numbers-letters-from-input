m = input("Input the value: ")

q = list(m)

n = 0

while n < len(q):
    if q[n].isdigit() == False:
        q.pop(n)
        
    else:
        n = n + 1

result = ''.join(q)
if result.isdigit() == True:
    print("After removing the letters we get:" , result)
else:
    print("After removing the numbers we get:" , result)
