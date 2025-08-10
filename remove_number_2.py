input = str(input("Put in the string "))

input = list(input)
vowals = ["a","e","i","o","u","0","1","2","3","4","5","6","7","8","9"," "]

n = 0


while n<len(input):
    if input[n] in vowals:
        input.pop(n)
        
    else:
        n = n+1


input = "".join(input)

print(input)

