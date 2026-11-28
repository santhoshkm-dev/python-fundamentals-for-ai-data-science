# Dict Manipulation

def create_dict():
    
    # "Key" : Value, --> this is the format / syntax of dictionary creation.
    students = {
        "name" : ["John", "Alice", "Arisu", "Kazaya"],
        "age" : (19, 18, 20, 19, 23),
        "course" : {
            "BCA", "B.Tech", "M.Tech", "BSC", "MCA"
        }        
    }
    
    for key, value in students.items():
        print("=" * 55 + f"\nKey : {key} | Value: {value}.")
        
    print("\n",type(students["name"]))
    print("\n",type(students["age"]))
    print("\n",type(students["course"]))
    
    return students

def dict_add_update(): # Bracket assignment & update().
    
    student = {
        "name": "Ali",
        "age": 20
    }

    student["grade"] = "A"        # new key: adds a pair
    student["age"] = 21           # existing key: updates the value
    print(student)

    student.update({"city": "Delhi", "age": 22})  # add/update several at once
    print(student)
        
def dict_remove(): # del(), pop(), popitem() & clear().
    
    student = {
        "name": "Ali",
        "age": 20,
        "grade": "A",
        "city": "Delhi"
   }

    age = student.pop("age")      # removes the key and returns its value
    print(age)

    del student["grade"]          # removes the key, returns nothing
    last = student.popitem()      # removes and returns the last inserted pair
    print(last)
    print(student)

    student.clear()               # empties the dictionary
    print(student)
    
def dict_access(): # Access — [ ], get(), keys(), values(), items().
    
    student = {
        "name": "Ali",
        "age": 20
    }

    print(student["name"])            # KeyError if the key is missing
    print(student.get("name"))        # same result for an existing key
    print(student.get("phone"))       # missing key: None instead of an error
    print(student.get
          ("phone", "N/A")
        )  # missing key: your default

    print(student.keys())
    print(student.values())
    print(student.items())

def dict_check(): # Check — in / not in  
     
    student = {
        "name": "Ali",
        "age": 20
    }

    print("name" in student)      # checks the KEYS
    print("phone" not in student)
    print("Ali" in student)       # False: values are not checked
