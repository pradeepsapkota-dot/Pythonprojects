# lists_excercises.py
# 20 basic exercises for manipulating lists.
# Each exercise is a function with a TODO for the student.
# Keep solutions simple: use core list methods, loops, slicing, and built-ins.

# 1) Return first element
a=[1,2,3]
def ex1_first(items: list[int]) -> int:
    # TODO: return the first element of items (assume list is not empty)
    print(a[0])
ex1_first(a)

# 2) Return last element
b=[1,2,3,4,5,6,7]
def ex2_last(items: list[int]) -> int:
    # TODO: return the last element of items (assume list is not empty)
    print(b[-1])
ex2_last(b)

# 3) Append value
def ex3_append(items: list[int], value: int) -> list[int]:
    # TODO: append value to items and return the list
    a.append(9)
    print(items)
ex3_append(a,value=9)
# 4) Insert at index
def ex4_insert(items: list[int], index: int, value: int) -> list[int]:
    # TODO: insert value at given index and return the list
    b[2]=99
    print(items)
ex4_insert(b,index=[2],value=99)

# 5) Remove first occurrence
def ex5_remove_first(items: list[int], value: int) -> list[int]:
    # TODO: remove the FIRST occurrence of value from items and return the list
    b.remove(1)
    print(items)
ex5_remove_first(b,value=1)

# 6) Pop last element
def ex6_pop_last(items: list[int]) -> tuple[list[int], int]:
    # TODO: remove and return the last element; return (updated_list, popped_value)
    popped_value=items.pop()
    return items,popped_value
updated, last = ex6_pop_last(a)
print("Updated List:",updated)
print("Popped Value:", last)
    

# 7) Slice first n elements
def ex7_slice_first_n(items: list[int], n: int) -> list[int]:
    # TODO: return a new list with the first n elements
    pass

# 8) Replace element at index
def ex8_replace_at(items: list[int], index: int, value: int) -> list[int]:
    # TODO: replace the element at index with value and return the list
    pass

# 9) Extend with another list
def ex9_extend(items: list[int], more: list[int]) -> list[int]:
    # TODO: add all elements of more to items (at the end) and return the list
    pass

# 10) Concatenate (without modifying inputs)
def ex10_concat(a: list[int], b: list[int]) -> list[int]:
    # TODO: return a new list that is a + b; do not change a or b
    pass

# 11) Reverse in place
def ex11_reverse(items: list[int]) -> list[int]:
    # TODO: reverse items IN PLACE and return the list
    pass

# 12) Sorted copy
def ex12_sorted_copy(items: list[int]) -> list[int]:
    # TODO: return a NEW list that is items sorted ascending (do not modify items)
    pass

# 13) Count occurrences
def ex13_count(items: list[int], value: int) -> int:
    # TODO: return how many times value appears in items
    pass

# 14) Index of first occurrence (or -1 if not found)
def ex14_index_of(items: list[int], value: int) -> int:
    # TODO: return index of first occurrence of value; if not found, return -1
    pass

# 15) Remove duplicates (preserve order)
def ex15_unique(items: list[int]) -> list[int]:
    # TODO: return new list with duplicates removed, preserving original order
    pass

# 16) Element-wise sum (same length)
def ex16_elementwise_sum(a: list[int], b: list[int]) -> list[int]:
    # TODO: return a new list where each element is a[i] + b[i]
    pass

# 17) Filter even numbers
def ex17_evens(items: list[int]) -> list[int]:
    # TODO: return a new list containing only even numbers from items
    pass

# 18) List to string (comma-separated)
def ex18_join_csv(items: list[int]) -> str:
    # TODO: return a string like "1,2,3" from items
    pass

# 19) Rotate right by k
def ex19_rotate_right(items: list[int], k: int) -> list[int]:
    # TODO: rotate the list to the right by k positions and return the NEW list
    pass

# 20) Flatten one level
def ex20_flatten_once(nested: list[list[int]]) -> list[int]:
    # TODO: flatten a list of lists one level deep (e.g., [[1,2],[3]] -> [1,2,3])
    pass
