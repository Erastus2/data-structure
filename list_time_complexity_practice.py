""" python list practice problems
focus: behavior, performance, Time complexity 
"""
# problem 1: accessing an element
lst =[10,20,40,60,40,70,80,40,90]
print(lst[3]) # O(1)

# problem 2: append N elements
lst =[]
for i in range(10):
    lst.append(i)   # amortized O(1)

# problem 3: insert an element in the beginning
lst.insert(0,100) # O(n)
print(lst)

# problem 4 : pop last element
lst.pop() # O(1)

# problem 5 : pop at index i
lst.pop(3) # O(n)

# problem 6 :search an element
x=40
print( x in lst)  # O(n)

# problem 7 : count occurrences
count =0
for item in range(len(lst)):
    if item == 40:                # O(n)
        count +=1

# problem 8: reverse a list
rev_list = lst[::-1]  # O(n)

# problem 9 :copy list
copied_list = lst.copy() # O(n)

# problem 10: Nested search(duplicate)
for i in range(len(lst)):
    for j in range(i+1,len(lst)):           # O(n^2)
        if lst[i] == lst[j]:
            print("Duplicate found")