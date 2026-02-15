def prime_no(n):
    flag = False 
    if n <2:
        return flag
    else:
        for i in range (2,n):
            if n%i==0:
                return flag
            else:
                flag =True
                return flag
num =int(input("enter a number :"))
print(prime_no(num))