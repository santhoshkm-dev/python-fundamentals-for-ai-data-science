def list_add():
    
    fruits = ["apple", "banana", "cherry"]
    
    fruits.append("mango")        # adds ONE item to the end
    print(fruits)
    
    # append adds whatever you give it as a single item
    nums = [1, 2]
    nums.append([3, 4])           # the whole list goes in as one item
    print(nums)
 
def list_insert(): 
      
    fruits = ["apple", "banana", "cherry"]

    fruits.insert(1, "grape")     # insert(position, value): goes in at index 1
    print(fruits)                 # items from index 1 onwards shift right

    fruits.insert(0, "kiwi")      # index 0 puts it at the very front
    print(fruits)

def list_extend():
       
    fruits = ["apple", "banana", "cherry"]

    fruits.extend(["kiwi", "lime"])   # adds EACH item from another list
    print(fruits)
    print(len(fruits))                # 3 + 2 = 5 items

def list_remove():  

    fruits = ["apple", "banana", "cherry", "banana"]

    fruits.remove("banana")       # removes the FIRST matching value only
    print(fruits)

    # fruits.remove("grape")      # ValueError: list.remove(x): x not in list

def list_pop(index):    
    
    fruits = ["apple", "banana", "cherry"]
    index = fruits.pop(3)

    last = fruits.pop()           # no index: removes and RETURNS the last item
    print(last)
    print(fruits)

    first = fruits.pop(0)         # with an index: removes and returns that item
    print(first)
    print(fruits)
    print(index)
    
def list_del():

    fruits = ["apple", "banana", "cherry", "mango"]

    del fruits[2]                 # deletes the item at index 2, returns nothing
    print(fruits)

    fruits.clear()                # empties the list; the variable still exists
    print(fruits)
    
def list_indexing():        
    fruits = ["apple", "banana", "cherry", "mango"]

    print(fruits[0])              # first item
    print(fruits[-1])             # last item
    print(fruits[1:3])            # slice: from index 1 up to (not including) 3
    print(fruits[:2])             # from the start up to index 2

def list_check_infoinindex():    

    fruits = ["apple", "banana", "cherry", "apple"]

    print("apple" in fruits)      # True if the value is anywhere in the list
    print("grape" in fruits)
    print(fruits.index("cherry")) # position of the first match
    print(fruits.count("apple"))  # how many times the value appears
    
def list_modify(): 

    fruits = ["apple", "banana", "cherry"]

    fruits[0] = "orange"          # replace the item at index 0
    print(fruits)

    fruits.reverse()              # flips the order in place
    print(fruits)