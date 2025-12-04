def positive(val):
    if val >0:
        return True
    else:
        return False
def negative(val):
    return True if val<0 else False
lst=[int(val) for val in input().split()]
filterobj1=filter(positive,lst)
filterobj2=filter(negative,lst)
plst=list(filterobj1)
nlst=list(filterobj2)
print('given values={}'.format(lst))
print('positive values={}'.format(plst))
print('negative values={}'.format(nlst))