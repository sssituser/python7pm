income = int(input('Enter Income : '))
if income>100000:
    if income<500000:
        print('Poverty Line')
    else:
        print('Above Poverty Line')
else:
    print('Below Poverty Line')