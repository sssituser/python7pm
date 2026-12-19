'''
Write a program to find the sum n numbers
num = 5     1+2+3+4+5 => 15
'''
start = 1
end = int(input('Enter a number : '))
sum = 0
while start<=end: # 1 <= 5 - T 2<=5 3<=5 4<=5 5<=5 6<=5
    print(start) #  1 2 3 4 5
    sum = sum + start # sum = 15
    start += 1  # start = 2 3 4 5 6
print(f'sum is : {sum}')