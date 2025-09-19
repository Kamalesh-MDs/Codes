def palindrome(n,k):
    current=n
    for i in range(1,k+1):
        rev=int(str(current)[::-1])
        current +=rev
        if str(current)==str(current)[::-1]:
            return(i,current)

    return(-1,-1)


n=89
k=20
res=palindrome(n,k)
print(res)
