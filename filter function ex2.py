positiveval=lambda lst:True if lst>0 else False
negativeval=lambda lst:True if lst<0 else False
lst=[10,20,30,40,-10,-12,-1,-13]
plst=list(filter(positiveval,lst))
nlst=list(filter(negativeval,lst))
print('given values={}'.format(lst))
print('positive values={}'.format(plst))
print('negative values={}'.format(nlst))
