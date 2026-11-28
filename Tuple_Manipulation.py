def tuple_add(): # Add - using concatenation.

    coords = (10, 20, 30)

    new_coords = coords + (40,)   # + builds a NEW tuple; (40,) needs the comma
    print(new_coords)
    print(coords)                 # the original is unchanged

    coords = coords + (40,)       # store the new tuple under the same name
    print(coords)

def tuple_remove(): # remove - not possible directly.   

    coords = (10, 20, 30)

    temp = list(coords)           # 1. copy into a list
    temp.remove(20)               # 2. edit the list
    coords = tuple(temp)          # 3. turn it back into a tuple
    print(coords)

    del coords                    # deletes the whole tuple (the variable is gone)
    # print(coords)               # NameError: name 'coords' is not defined
    
def tuple_access(): # Access - indexing, slicing & unpacking.

    coords = (10, 20, 30)

    print(coords[0])              # indexing works like a list
    print(coords[0:2])            # slicing returns a new tuple

    x, y, z = coords              # unpacking: one variable per item
    print(x, y, z)
    
def tuple_checkinfo(): # Check Info - in using, index() & count().
        
    coords = (10, 20, 30, 10)

    print(20 in coords)           # membership check
    print(coords.index(20))       # position of the first 20
    print(coords.count(10))       # 10 appears twice