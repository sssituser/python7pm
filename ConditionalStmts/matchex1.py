num1 = int(input('Enter num1 : '))
num2 = int(input('Enter num2 : '))
choice = input('Add Sub Mul Div  Rem Exp Enter your choice : ')
match choice:
    case 'Add':
        print(f'Sum is : {num1+num2}')
    case 'Sub':
        print(f'Sub is : {num1-num2}')
    case 'Mul':
        print(f'Mul is : {num1*num2}')
    case 'Div':
        print(f'Quo is : {num1//num2}')
    case 'Rem':
        print(f'Rem is : {num1%num2}')
    case 'Exp':
        print(f'Exp is : {num1**num2}')
    case _:
        print('Invalid choice...')