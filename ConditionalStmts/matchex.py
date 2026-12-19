num1 = int(input('Enter num1 : '))
num2 = int(input('Enter num2 : '))
choice = int(input('1.Add 2.Sub 3.Mul 4.Div 5.Rem 6.Exp Enter your choice : '))
match choice:
    case 1:
        print(f'Sum is : {num1+num2}')
    case 2:
        print(f'Sub is : {num1-num2}')
    case 3:
        print(f'Mul is : {num1*num2}')
    case 4:
        print(f'Quo is : {num1//num2}')
    case 5:
        print(f'Rem is : {num1%num2}')
    case 6:
        print(f'Exp is : {num1**num2}')
    case _:
        print('Invalid choice...')