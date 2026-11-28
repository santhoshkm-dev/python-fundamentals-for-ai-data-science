# Set Manipulation

def creating_set():
    creating_set = set(
        
        # --- Code Block ---
        
    )   # Set creation
    option_2 = {
        "Hello", "Hi", "Welcome", True, 50, 50.5, 10+10 # Unordered row while printing a set.
    }

    print(type(creating_set))
    print(type(option_2))
    print(option_2)

def set_add_or_update(): # add function in set.
    
    colors = {"red", "green", "blue"}

    colors.add("yellow")          # adds one item
    colors.add("red")             # already there: no change, no error
    print(len(colors))

    colors.update(["pink", "white"])  # adds several items at once
    print(len(colors))
    print(colors)                 # order may differ on your machine
    
def set_remove(): # remove(), pop(), discard() & clear().
    
    colors = {"red", "green", "blue"}

    colors.remove("red")          # removes it; raises KeyError if missing
    colors.discard("red")         # already gone: discard does nothing, no error
    print(len(colors))

    item = colors.pop()           # removes and returns an arbitrary item
    print(len(colors))

    colors.clear()                # empties the set
    print(colors)
    
def access(): # Looping with no index!
    
    colors = {"red", "green", "blue"}

    # colors[0]                   # TypeError: 'set' object is not subscriptable
    for c in colors:              # visit each item once, in no fixed order
        print(c)
        
def set_operations(): # Union, Intersecion & Difference!
    
    a = {"Ali", "Sara", "John"}   # class A
    b = {"Sara", "John", "Mia"}   # class B

    print(a | b)                  # union: everyone in either class
    print(a & b)                  # intersection: students in both classes
    print(a - b)                  # difference: only in class A
    print("Mia" in b)             # membership check