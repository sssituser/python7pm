'''
Create a console app which generates numbers from the given number to 1
input : 5  res  5 4 3 2 1
'''
start = int(input('Enter a number : ')) # 5
end = 1

while start >= end:
    print(start)
    start = start-1