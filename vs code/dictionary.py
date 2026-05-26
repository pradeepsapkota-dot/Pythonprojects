# dictionaries_excercises.py
# 20 basic exercises for manipulating dictionaries.
# Each exercise is a function with a TODO for the student.
# Keep solutions simple: use core dict methods, loops, and built-ins.

# 1) Get value by key
s={"name":"Pradeep", "age": 23, "grade":"A" }
def ex1_get_value(d: dict[str, int], key: str) -> int | None:
    """Return the value for 'key' or None if not found."""
    
    # TODO: use get
    if key in s:
        return(s[key])
    else:
        return None
    

        
        
print(ex1_get_value(s,"name"))








print(s["name"])


# 2) Set/overwrite a key
s={"Name": "Sugam", "Age": 25, "Place": "Jungle"}
print(s)
def ex2_set_value(d: dict[str, int], key: str, value: int) -> dict[str, int]:
    """Set d[key] = value and return the dict."""
    # TODO
    d[key]=value
    return d
new=ex2_set_value(s,"Age",20)
print(new)
    

# 3) Add key only if absent
a={"Class": 12, "ID": 15, "Name": "Ishan"}
def ex3_setdefault(d: dict[str, int], key: str, default: int) -> dict[str, int]:
    """If key not in d, set it to default. Return the dict."""
    # TODO: use setdefault
    d.setdefault(key, default)
    return d
t=ex3_setdefault(a,"Age",1)
print(t)

# 4) Remove key safely
b={"Name": "Danish","Grade":"A","Caste":"Bramin"}
print(b)
def ex4_remove_key(d: dict[str, int], key: str) -> dict[str, int]:
    """Remove key if present (do nothing otherwise). Return the dict."""
    # TODO: use pop with default or check membership
    d.pop(key,None)
    return d
n=ex4_remove_key(b,"Name")
print(n)

# 5) List of keys
e={"Name": "Alice","Age":21, "Grade": "A"}
def ex5_keys_list(d: dict[str, int]) -> list[str]:
    """Return a list of all keys in d."""
    # TODO
    return list(d.keys())
i=ex5_keys_list(e)
print(i)