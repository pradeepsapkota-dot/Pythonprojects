# =============================
# Section 6 — Strings (NO SLICING)
# =============================
# Focus: literals, escaping, indexing (single char only), methods, searching/replacing,
# membership tests, prefix/suffix checks, splitting/joining, formatting, and building strings with loops.
# NOTE: This section avoids ALL slicing operations (no s[a:b], no s[::-1], etc.).

# ---------------------------------
# Example 6.1 — String literals & escaping
# ---------------------------------
s1 = "Hello, \"Python\"!"
s2 = 'It\'s a great day.'
s3 = "Line1\nLine2"
print(s1)
print(s2)
print(s3)

# Task 6.1 — Create a string that shows a tab between two words using \t and print it.
s="Suagm\tSathi"
print(s)

# ---------------------------------
# Example 6.2 — Character access (indexing only, no slicing)
# ---------------------------------
name = "HAMK"
# Access individual characters by index:
print(name[0])  # 'H'
print(name[1])  # 'A'
print(name[2])  # 'M'
print(name[3])  # 'K'

# Task 6.2 — Given text = "programming", print: the first character and the last character
# (Hint: the last character index is len(text) - 1).
text="programming"
print("First character:", text[0])
print("Last character:", text[len(text)-1])
# ---------------------------------
# Example 6.3 — Strings are immutable (rebuild using concatenation)
# ---------------------------------
word = "cat"
# word[0] = "b"   #  TypeError
new_word = "b" + word[1] + word[2]  # rebuild without slicing
print(new_word)  # 'bat'

# Task 6.3 — Given base = " Finland", build "HAMK Finland" by prefixing "HAMK" (no slicing).
base="Finland"
new="HAMK"+ " " +base
print(new)
# ---------------------------------
# Example 6.4 — Case methods
# ---------------------------------
msg = "PyThOn"
print(msg.lower())     # 'python'
print(msg.upper())     # 'PYTHON'
print(msg.title())     # 'Python'
print(msg.swapcase())  # 'pYtHoN'

# Task 6.4 — With phrase = "welcome TO hamk", print lower, upper, and title versions on separate lines.
phrase="welcome To hamk"
print(phrase.lower())
print(phrase.upper())
print(phrase.title())

# ---------------------------------
# Example 6.5 — Trimming whitespace
# ---------------------------------
raw = "   hello  \n"
print(repr(raw.strip()))   # remove both sides
print(repr(raw.lstrip()))  # left only
print(repr(raw.rstrip()))  # right only

# Task 6.5 — Given messy = "  data ,  science  ", print a cleaned version without surrounding spaces.
messy=" data, science "
print(repr(messy.strip()))

# ---------------------------------
# Example 6.6 — Searching (find, rfind, count, in)
# ---------------------------------
text = "banana bandana"
print(text.find("ana"))     # first index
print(text.rfind("ana"))    # last index
print(text.count("an"))     # occurrences
print("ban" in text)        # membership

# Task 6.6 — With t = "statistics", print index of first 'st', index of last 'st', and count of 't'.
t="statistics"
print(t.find("st"))
print(t.rfind("st"))
print(t.count("t"))

# ---------------------------------
# Example 6.7 — Replacing
# ---------------------------------
line = "2025-09-11"
print(line.replace("-", "/"))         # '2025/09/11'
print(line.replace("-", " ", 1))      # replace first only

# Task 6.7 — Given path = "C:\\Users\\Student\\Docs", replace backslashes with forward slashes.
path="C:\\Users\\Student\\Docs"
print(path.replace("\\","//"))

# ---------------------------------
# Example 6.8 — startswith / endswith
# ---------------------------------
fname = "report_final.pdf"
print(fname.startswith("report_"))
print(fname.endswith(".pdf"))

# Task 6.8 — Given url = "https://hamk.fi/index.html", check if it starts with "https://" and ends with ".html".
url = "https://hamk.fi/index.html"
print(url.startswith("https://"))
print(url.endswith(".html"))

# ---------------------------------
# Example 6.9 — split and join
# ---------------------------------
csv = "Alice,Bob,Charlie"
names = csv.split(",")
print(names)
joined = " | ".join(names)
print(joined)

# Task 6.9 — Given sentence = "one two  three   four", split on whitespace and join with single spaces.
sentence = "one two  three   four"
a=sentence.split( )
print(a)
b=" ".join(a)
print(b)

# ---------------------------------
# Example 6.10 — isalpha / isdigit / isalnum
# ---------------------------------
print("HAMK".isalpha())     # True
print("2025".isdigit())     # True
print("CS50".isalnum())     # True
print("3.14".isdigit())     # False ('.' is not a digit)

# Task 6.10 — For code = "A12B", print whether it's all alpha, all digits, or alphanumeric.
code="A12B"
print(code.isalpha())   #Flase
print(code.isdigit())   #Flase
print(code.isalnum())   #True
# ---------------------------------
# Example 6.11 — Case-insensitive comparisons
# ---------------------------------
ans = "Yes"
if ans.lower() == "yes":
    print("Confirmed")

# Task 6.11 — Given key = "PyThOn", test membership of "python" in key ignoring case (print True/False).
key="PyThOn"
print("python".lower() in key.lower())

# ---------------------------------
# Example 6.12 — F-strings and formatting
# ---------------------------------
item = "Notebook"
price = 3.4567
qty = 4
print(f"{item}: {qty} pcs @ €{price:.2f} each -> total €{qty*price:.2f}")

# Task 6.12 — Using variables city = "Riihimäki", temp = 17.349, print: "Riihimäki: 17.3°C".
city="Riihimäki"
temp=17.349
print(f"{city}: {temp:.1f}°C")

# ---------------------------------
# Example 6.13 — Palindrome (no slicing, use reversed or a loop)
# ---------------------------------
p = "Level"
normalized = p.lower()
print("".join(reversed(normalized)) == normalized)  # True

# Task 6.13 — Given s = "Never odd or even", check palindrome ignoring spaces and case (no slicing).
# Hint: build a cleaned string by iterating characters, keeping only letters/digits.
# Then compare to its reversed() version.


# ---------------------------------
# Example 6.14 — Building strings with loops (reverse without slicing)
# ---------------------------------
text2 = "HAMK"
rev = ""
for ch in text2:
    rev = ch + rev  # prepend to build reversed string
print(rev)  # 'KMAH'

# Task 6.14 — Given word = "university", build and print its reverse using a loop (no slicing).
t="university"
rev=""
for ch in t:
    rev= ch + rev
print(rev)