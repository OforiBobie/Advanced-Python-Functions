#crete the list
numbers=[1,2,3,4,5]
#cretae a function that squares a number
def square(x):
    return x**2
#map the function on the list(execute the function on each memmber of the list)
mapped_list=map(square,numbers)
#convet back into a list
squared_list=list(mapped_list)
#display the result
print("Original List",numbers)
print("Squared list:",squared_list)