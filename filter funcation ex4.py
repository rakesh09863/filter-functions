lst=[word for word in input().split()]
plst=list(filter(lambda lst: lst==lst[::-1],lst))
print('list of pslindrome=',plst)