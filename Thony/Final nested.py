""" Practice #7 

Create a nested dictionary called library with this data:

"Fiction": {"books": 120, "shelf": 4}
"Science": {"books": 80, "shelf": 2}
"History": {"books": 60, "shelf": 1}
Then:

Add a new section "Technology" with 100 books and shelf 5.
Update "Science" to have 90 books.
Delete "History".
Loop through the dictionary and print:
Section: Fiction, Books: 120, Shelf: 4"""


a={"Fiction": {"books": 120, "shelf": 4},
"Science": {"books": 80, "shelf": 2},
"History": {"books": 60, "shelf": 1}}

a["Technology"]={"books": 100, "shelf":5}
a["Science"]["books"]=90
del a ["History"]
for section,info in a.items():
    print(f"Section {section} books:{info['books']} shelf:{info['shelf']}")
    


