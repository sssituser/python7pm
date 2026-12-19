num1 = int(input('Enter num1 : '))
num2 = int(input('Enter num2 : '))
choice = input('+ - * /  % ** Enter your choice : ')
match choice:
    case '+':
        print(f'Sum is : {num1+num2}')
    case '-':
        print(f'Sub is : {num1-num2}')
    case '*':
        print(f'Mul is : {num1*num2}')
    case '/':
        print(f'Quo is : {num1//num2}')
    case '%':
        print(f'Rem is : {num1%num2}')
    case '**':
        print(f'Exp is : {num1**num2}')
    case _:
        print('Invalid choice...')