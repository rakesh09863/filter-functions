#print length=3 or 4
lst=[word for word in input().split()]
obj34=list(filter(lambda lst:lst.isalpha() and 3<=len(lst)<=4,lst))
print(obj34)