'''
if con-1 :
    if con-2:
        stmts-1
    else:
        stmts-2
else:
    stmts-3

case 1 : con-1 True con-2 -True Interpreter Executes stmt-1
case 2 : con-1 True con-2  False Interpreter Executes stmts-2
case 3 : con-1 False stmts-3 can be executed

Create a console Application which reads a number and find the 
+ve number and single digit

>0  +ve
<10

'''
num = int(input('Enter num1 : ')) #0 8  6000
if num>0:
    if num<10:
        print(f'{num} is +Ve and single digit')
    else:
        print(f'{num} is +ve but not single digit')
else:
    print(f'num may -ve or zero')

