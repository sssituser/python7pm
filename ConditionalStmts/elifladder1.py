'''
Create a Console Application which reads 3 subjects
marks of a students and show the result got passed
in which GRADE

if con1 :
   stmts-1
elif con-2:
    stmts-2
elif con-3:
    stmts-3
....
...
else:
    stmt

'''
sub1 = int(input('Enter Subject-1 Marks : '))
sub2 = int(input('Enter Subject-2 Marks : '))
sub3 = int(input('Enter Subject-3 Marks : '))
per= (sub1+sub2+sub3)//3
if sub1<35 or sub2<35 or sub3<35:
    print('Student Failed')
elif per>=80:
     print('Passed In A Grade')
elif per>=70:
     print('Passed In B Grade')
elif per>=60:
     print('Passed In C Grade')
elif per>=50:
     print('Passed In D Grade')
elif per>=35:
     print('Passed In E Grade')
