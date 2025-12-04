lst=[int(val) for val in input().split()]
plst=list(filter(lambda lst:True if lst>0 else False,lst))
nlst=list(filter(lambda lst: True if lst<0 else False,lst))
print('given lst={}'.format(lst))
print('positive values={}'.format(plst))
print('negative values={}'.format(nlst))