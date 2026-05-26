# slice_string.py
# 20 basic exercises about slicing strings for practice.
# Each exercise is a function with a TODO for the student.

# 1) First 3 characters
f=str(input("Enter a word: "))
def ex1_first_three(s: str) -> str:
    # TODO: return the first 3 characters of s
    print(s[:3])
ex1_first_three(f)

# 2) Last 3 characters
r=str(input("Enter a word: "))
def ex2_last_three(s: str) -> str:
    # TODO: return the last 3 characters of s
    print(s[-3:])
ex2_last_three(r)

# 3) Middle characters (index 2 to 5)
j=str(input("Enter a word: "))
def ex3_middle_2_to_5(s: str) -> str:
    # TODO: return characters from index 2 up to 5 (not including 5)
    print(s[2:6])
ex3_middle_2_to_5(j)

# 4) Reverse string
l=str(input("Enter a word: "))
def ex4_reverse(s: str) -> str:
    # TODO: return the reverse of s using slicing
    print(s[::-1])
ex4_reverse(l)
# 5) Every second character
k=str(input("Enter a word: "))
def ex5_every_second(s: str) -> str:
    # TODO: return every 2nd character from s
    print(s[::2])
ex5_every_second(k)

# 6) Every third character
def ex6_every_third(s: str) -> str:
    # TODO: return every 3rd character from s
    pass

# 7) Remove first and last character
def ex7_remove_edges(s: str) -> str:
    # TODO: return s without its first and last character
    pass

# 8) First half of the string
def ex8_first_half(s: str) -> str:
    # TODO: return the first half of s
    pass

# 9) Second half of the string
def ex9_second_half(s: str) -> str:
    # TODO: return the second half of s
    pass

# 10) First 5 characters reversed
def ex10_first5_reversed(s: str) -> str:
    # TODO: return the first 5 characters in reverse order
    pass

# 11) Last 5 characters reversed
def ex11_last5_reversed(s: str) -> str:
    # TODO: return the last 5 characters in reverse order
    pass

# 12) From index 1 to -1 (exclude first and last)
def ex12_inner(s: str) -> str:
    # TODO: return substring from index 1 to -1
    pass

# 13) Odd index characters
def ex13_odd_indices(s: str) -> str:
    # TODO: return characters at odd indices
    pass

# 14) Even index characters
def ex14_even_indices(s: str) -> str:
    # TODO: return characters at even indices
    pass

# 15) Slice with negative step (reverse skipping)
def ex15_reverse_skip(s: str) -> str:
    # TODO: return s reversed but skipping every 2nd char
    pass

# 16) First 2 and last 2 characters
def ex16_first2_last2(s: str) -> str:
    # TODO: return the first 2 and last 2 characters concatenated
    pass

# 17) Characters 3 to 8
def ex17_3_to_8(s: str) -> str:
    # TODO: return characters from index 3 up to 8
    pass

# 18) Last 7 characters
def ex18_last7(s: str) -> str:
    # TODO: return the last 7 characters of s
    pass

# 19) All but last 3 characters
def ex19_all_but_last3(s: str) -> str:
    # TODO: return everything except the last 3 characters
    pass

# 20) String without middle character (if odd length)
def ex20_remove_middle(s: str) -> str:
    # TODO: if s length is odd, remove the middle character
    # Otherwise, return s unchanged
    pass
