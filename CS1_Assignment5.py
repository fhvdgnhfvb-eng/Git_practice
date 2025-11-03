#Exercise1

v = [4, 6, 5, 2, 8, 11, 10, 9, 28, 3]

odd_numbers = list(filter(lambda x: x % 2 != 0, v))
even_numbers = list(filter(lambda x: x % 2 == 0, v))

print("Odd numbers:", *odd_numbers)
print("Even numbers:", *even_numbers)


#Exercise2

n = int(input("Input n: "))

v = [int(input(f"Input v[{i}]: ")) for i in range(n)]

while True:
    x = int(input("Input x: "))
    
    found = list(filter(lambda num: num == x, v))
    print(f"Value {x} appears {len(found)} time(s) in the array.")
    
    cont = int(input("Would you like to continue (1=yes, 0=no)? "))
    if cont == 0:
        print("Program terminated.")
        break


#Exercise3 

v = [5, 1, 7, 9, 11, 13, 2, 17, 19, 21]
w = [3, 33, -4, 5, 6, 0, 1, 1, 19, 17]

diffs = [(i, abs(v[i] - w[i])) for i in range(len(v))]

max_i, max_diff = max(diffs, key=lambda t: t[1])

print(f"Max diff: {max_diff} at index {max_i}")


#Exercise4

base = [1, -2, 3, 4, -5]
exp  = [4, 3, 2, 3, 2]

power = [base[i] ** exp[i] for i in range(len(base))]

print("Power array:", power)



#Exercise5

v = [2.0, 3.1, 4.3, -10.6, -2.0, 5.2, 1.2, 8.9, 3.1, -9.2, 8.3]
DIM = len(v)

max_length = 0       
max_start = 0
current_length = 0   
current_start = 0    

for i in range(DIM):
    if v[i] > 0:                        
        if current_length == 0:         
            current_start = i
        current_length += 1             
    else:
        if current_length > max_length: 
            max_length = current_length
            max_start = current_start
        current_length = 0              

if current_length > max_length:
    max_length = current_length
    max_start = current_start

print(f"The longest positive sequence ({max_length} elements) starts from index {max_start}.")
