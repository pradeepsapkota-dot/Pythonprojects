# dictionaries_excercises.py
# 20 basic exercises for manipulating dictionaries.
# Each exercise is a function with a TODO for the student.
# Keep solutions simple: use core dict methods, loops, and built-ins.

# 1) Get value by key
s = {"name": "Pradeep", "age": 23, "grade": "A"}


def ex1_get_value(d: dict[str, int], key: str) -> int | None:
    """Return the value for 'key' or None if not found."""

    # TODO: use get
    if key in s:
        return (s[key])
    else:
        return None


print(ex1_get_value(s, "name"))


# 2) Set/overwrite a key
s = {"Name": "Sugam", "Age": 25, "Place": "Jungle"}
print(s)


def ex2_set_value(d: dict[str, int], key: str, value: int) -> dict[str, int]:
    """Set d[key] = value and return the dict."""
    # TODO
    d[key] = value
    return d


new = ex2_set_value(s, "Age", 20)
print(new)


# 3) Add key only if absent
s = {"Name": "Sugam", "Age": 25, "Place": "Jungle"}
print(s)


def ex3_setdefault(d: dict[str, int], key: str, default: int) -> dict[str, int]:
    """If key not in d, set it to default. Return the dict."""
    # TODO: use setdefault
    d.setdefault(key, default)
    return d


get = ex3_setdefault(s, "Name", "Done")
get_1 = ex3_setdefault(s, "Room", "B102")
print(get)
print(get_1)
# 4) Remove key safely
s = {"Name": "Sugam", "Age": 25, "Place": "Jungle"}


def ex4_remove_key(d: dict[str, int], key: str) -> dict[str, int]:
    """Remove key if present (do nothing otherwise). Return the dict."""
    # TODO: use pop with default or check membership
    d.pop(key)
    return d


print(ex4_remove_key(s, "Age"))
# 5) List of keys
s = {"Name": "Sugam", "Age": 25, "Place": "Jungle"}


def ex5_keys_list(d: dict[str, int]) -> list[str]:
    """Return a list of all keys in d."""
    # TODO
    return list(d.keys())


print(ex5_keys_list(s))

# 6) List of values

s={"Name": "Sugam", "Age": 25, "Place": "Jungle"}
def ex6_values_list(d: dict[str, int]) -> list[int]:
    """Return a list of all values in d."""
    # TODO
    return list(d.values())
print(ex6_values_list(s))

# 7) List of (key, value) pairs

s={"Name": "Sugam", "Age": 25, "Place": "Jungle"}
def ex7_items_list(d: dict[str, int]) -> list[tuple[str, int]]:
    """Return a list of (key, value) pairs."""
    # TODO
    return list(d.items())
print (ex7_items_list(s))

# 8) Merge two dicts (b overwrites a)
s={"Name": "Sugam", "Age": 25, "Place": "Jungle"}
i={"Name": "Ishan", "Age": 25, "Place": "Prison"}

def ex8_merge(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    """Return a NEW dict with keys from a and b (b wins on conflicts)."""
    # TODO: use | operator or copy/update pattern
    return a | b
print(ex8_merge(s,i))

# 9) Invert mapping (assume values are unique)

s={"Name": "Sugam", "Age": 25, "Place": "Jungle"}
def ex9_invert(d: dict[str, int]) -> dict[int, str]:
    """Return a new dict where values become keys and keys become values."""
    # TODO: build new dict via loop or comprehension
    result = {}
    for k,v in d.items():
        result[v] = k
    return result
print(ex9_invert(s))
# 10) Sum of values
s={"Name": "Sugam", "Age": 25, "Place": "Jungle", "Class": 10}

def ex10_sum_values(d: dict[str, int]) -> int:
    """Return the sum of all integer values in d."""
    # TODO: use sum
    return sum(v for v in d.values() if isinstance(v, int))
print(ex10_sum_values(s))

# 11) Max value key (first by value, then by key for ties)


def ex11_key_of_max(d: dict[str, int]) -> str | None:
    """Return the key with the largest value; None if empty. Tie-break by key (min)."""
    # TODO: handle empty dict; use max with key function
    pass

# 12) Count characters in a string


def ex12_char_count(s: str) -> dict[str, int]:
    """Return a dict with character frequencies of s."""
    # TODO: loop and increment counts
    pass

# 13) Word frequency (split on whitespace)


def ex13_word_freq(s: str) -> dict[str, int]:
    """Return a dict counting words in s (case-sensitive, whitespace split)."""
    # TODO
    pass

# 14) Filter by minimum value


def ex14_filter_min(d: dict[str, int], min_value: int) -> dict[str, int]:
    """Return a NEW dict with items where value >= min_value."""
    # TODO
    pass

# 15) Increment a counter


def ex15_increment(d: dict[str, int], key: str, amount: int = 1) -> dict[str, int]:
    """Increase d[key] by amount, creating it if missing. Return the dict."""
    # TODO: use get or setdefault
    pass

# 16) Rename a key if present


def ex16_rename_key(d: dict[str, int], old: str, new: str) -> dict[str, int]:
    """If 'old' in d, move its value to 'new' (overwriting), and delete 'old'. Return d."""
    # TODO
    pass

# 17) Pop any item


def ex17_pop_any(d: dict[str, int]) -> tuple[dict[str, int], tuple[str, int] | None]:
    """Pop and return an arbitrary (key, value) using popitem(); if empty return (d, None)."""
    # TODO: handle empty dict
    pass

# 18) From keys with default


def ex18_fromkeys(keys: list[str], default: int) -> dict[str, int]:
    """Return a new dict created from keys, each mapped to default."""
    # TODO: use dict.fromkeys
    pass

# 19) Get nested value


def ex19_get_nested(student: dict[str, dict[str, int]], outer: str, inner: str) -> int | None:
    """Given a nested dict, return student[outer][inner] if it exists, else None."""
    # TODO: nested gets
    pass

# 20) Normalize keys to lowercase


def ex20_lower_keys(d: dict[str, int]) -> dict[str, int]:
    """Return NEW dict with all string keys converted to lowercase (values unchanged)."""
    # TODO: dict comprehension
    pass
